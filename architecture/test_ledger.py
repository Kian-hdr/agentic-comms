import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ledger import claim, record_receipt, reserve, transfer


class OwnershipTests(unittest.TestCase):
    def test_simultaneous_writers_and_stale_handoff(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.sqlite"
            thread = ("email", "shop", "blue")
            with ThreadPoolExecutor(2) as pool:
                results = list(pool.map(lambda role: claim(path, thread, role), ["a", "b"]))
            self.assertEqual(results.count((1,)), 1)
            winner = ["a", "b"][results.index((1,))]
            self.assertTrue(transfer(path, thread, winner, 1, "specialist"))
            self.assertFalse(reserve(path, thread, winner, 1, "x"))
            with ThreadPoolExecutor(2) as pool:
                sends = list(pool.map(lambda _: reserve(path, thread, "specialist", 2, "x"), range(2)))
            self.assertEqual(sum(sends), 1)
            self.assertFalse(transfer(path, thread, "specialist", 2, "other"))
            self.assertFalse(reserve(path, thread, "specialist", 2, "y"))
            self.assertTrue(record_receipt(path, thread, "x", "outbound-demo"))
            self.assertFalse(reserve(path, thread, "specialist", 2, "x"))
            self.assertTrue(reserve(path, thread, "specialist", 2, "y"))
            self.assertEqual(claim(path, ("email", "another", "blue"), "a"), (1,))


if __name__ == "__main__":
    unittest.main()
