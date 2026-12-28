"""Backend regression tests using fabricated credentials and an offline transport."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import io
import json
from pathlib import Path
import tempfile
from threading import Event
import unittest
from unittest.mock import MagicMock, patch
import urllib.error

import bridge


class BridgeTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.inbox = self.root / "incoming"
        self.inbox.mkdir(mode=0o700)
        self.state = self.root / "state"
        self.store = bridge.Bridge(self.state)
        self.url = "https://fixture.grok.com/routines/alpha"
        self.key = "fictional-test-key"
        self.store.register("alpha", self.url, self.key, self.inbox)
        self.store.register("beta", self.url.replace("alpha", "beta"), self.key)

    @contextmanager
    def capture(self, outcome=("accepted", 200)):
        requests = []
        def record(_conf, payload):
            requests.append(dict(payload))
            return outcome
        with patch.object(bridge, "post", side_effect=record):
            yield requests

    @staticmethod
    def reply(request):
        fields = {k: request[k] for k in ("protocol", "job_id", "nonce")}
        return dict(fields, status="completed", answer="The fictional indicator is blue.")

    def test_concurrent_replays_cannot_send_twice(self):
        entered, finish = Event(), Event()
        def waiting_transport(_conf, _payload):
            entered.set()
            if not finish.wait(10):
                self.fail("Test never released the mock transport")
            return "accepted", 200
        args = ("alpha", "Read the sample.", "concurrent-01")
        with patch.object(bridge, "post", side_effect=waiting_transport) as transport:
            with ThreadPoolExecutor(max_workers=8) as pool:
                original = pool.submit(self.store.submit, *args)
                try:
                    self.assertTrue(entered.wait(5))
                    # Independent connections see the persisted reservation while
                    # the original provider call has not yet returned.
                    copies = list(pool.map(lambda _: bridge.Bridge(self.state).submit(*args), range(20)))
                    self.assertEqual({r["status"] for r in copies}, {"delivery_unknown"})
                finally:
                    finish.set()
                sent = original.result(timeout=5)
        self.assertEqual(transport.call_count, 1)
        self.assertEqual(sent["status"], "accepted")
        self.assertEqual({r["job_id"] for r in copies}, {sent["job_id"]})

    def test_unknown_delivery_and_request_identity_survive_restart(self):
        with self.capture(("delivery_unknown", None)) as wire:
            sent = self.store.submit("alpha", "Read the sample.", "example-request")
            reopened = bridge.Bridge(self.state)
            self.assertEqual(reopened.submit("alpha", "Read the sample.", "example-request"), sent)
            self.assertEqual(reopened.result("alpha", sent["job_id"])["status"], "pending")
            with self.assertRaises(bridge.BridgeError):
                reopened.submit("alpha", "Change the sample.", "example-request")
            with self.assertRaises(bridge.BridgeError):
                reopened.result("beta", sent["job_id"])
            self.assertEqual(len(wire), 1)
            other = reopened.submit("beta", "Read the sample.", "example-request")
            self.assertNotEqual(other["job_id"], sent["job_id"])
            self.assertEqual(wire[-1]["protocol"], "grokbot-beta-v1")
            self.assertNotIn("nonce", sent)
            self.assertNotIn(wire[0]["nonce"], json.dumps(reopened.jobs("alpha")))

    def test_private_result_mount_and_conflicting_replay(self):
        with self.capture() as wire:
            sent = self.store.submit("alpha", "Read the sample.", "mount-test-01")
        job = sent["job_id"]
        envelope = self.reply(wire[0])
        drop = self.inbox / (job + ".json")
        target = self.root / "elsewhere.json"
        target.write_text(json.dumps(envelope))
        target.chmod(0o600)
        drop.symlink_to(target)
        with self.assertRaises(bridge.BridgeError):
            self.store.result("alpha", job)
        drop.unlink()
        drop.write_text(json.dumps(envelope))
        drop.chmod(0o644)
        with self.assertRaises(bridge.BridgeError):
            self.store.result("alpha", job)
        drop.chmod(0o600)
        self.inbox.chmod(0o755)
        with self.assertRaises(bridge.BridgeError):
            self.store.result("alpha", job)
        self.inbox.chmod(0o700)
        answer = self.store.result("alpha", job)
        drop.unlink()
        self.assertEqual(answer["answer"], envelope["answer"])
        self.assertEqual(bridge.Bridge(self.state).result("alpha", job), answer)
        self.assertEqual(self.store.import_result("alpha", job, envelope), answer)
        with self.assertRaises(bridge.BridgeError):
            self.store.import_result("alpha", job, dict(envelope, answer="A different answer."))

    def test_import_correlation_and_exact_prior_answer(self):
        with self.capture() as wire:
            job = self.store.submit("beta", "Read the sample.", "read-sample-01")["job_id"]
            reply = self.reply(wire[0])
            self.assertEqual(set(wire[0]), {"protocol", "job_id", "nonce", "task"})
            for changes in ({"bot": "alpha"}, {"protocol": "other-v1"}, {"nonce": "incorrect"},
                            {"job_id": "0"*32}, {"status": "in_progress"}, {"answer": "  "}):
                with self.subTest(changes=changes), self.assertRaises(bridge.BridgeError):
                    self.store.import_result("beta", job, dict(reply, **changes))
            with self.assertRaises(bridge.BridgeError):
                self.store.submit("beta", "Explain the answer.", "follow-up-01", job)
            self.store.import_result("beta", job, json.dumps(reply))
            with self.assertRaises(bridge.BridgeError):
                self.store.submit("alpha", "Explain the answer.", "follow-up-01", job)
            next_job = self.store.submit("beta", "Explain the answer.", "follow-up-01", job)
            self.assertEqual(wire[-1]["prior_answer"], reply["answer"])
            self.assertEqual(next_job["after_job"], job)
            with self.assertRaises(bridge.BridgeError):
                self.store.submit("beta", "Explain the answer.", "follow-up-01")
            self.assertEqual(len(wire), 2)

    def test_registration_boundaries(self):
        invalid = (self.url, self.url.replace("fixture.grok.com", "FIXTURE.GROK.COM"),
                   "https://grok.com.example.org/hook", "https://grok.com@other.example/hook",
                   "https://grok.com:8080/hook", "http://grok.com/hook", "https://grok.com/hook#fragment")
        for url in invalid:
            with self.subTest(url=url), self.assertRaises(bridge.BridgeError):
                self.store.register("gamma", url, self.key)
        nested = self.inbox / "nested"
        nested.mkdir(mode=0o700)
        for directory in (self.inbox, nested, self.state):
            with self.subTest(directory=directory.name), self.assertRaises(bridge.BridgeError):
                self.store.register("gamma", self.url.replace("alpha", "gamma"), self.key, directory)
        self.assertEqual(self.state.stat().st_mode & 0o077, 0)
        self.assertEqual(self.store.database.stat().st_mode & 0o077, 0)
        self.assertNotIn(self.key, json.dumps(self.store.status("alpha")))

    def test_http_contract_and_no_redirects(self):
        for code, expected in ((200, "accepted"), (204, "delivery_unknown"), (302, "delivery_unknown"),
                               (403, "provider_rejected"), (503, "delivery_unknown"), (None, "delivery_unknown")):
            opener = MagicMock()
            if code is None:
                opener.open.side_effect = urllib.error.URLError("fixture timeout")
            elif code >= 300:
                opener.open.side_effect = urllib.error.HTTPError(self.url, code, "", {}, io.BytesIO())
            else:
                opener.open.return_value.__enter__.return_value.status = code
            with self.subTest(code=code), patch("urllib.request.build_opener", return_value=opener) as factory:
                payload = {"task": "Offline fixture"}
                self.assertEqual(bridge.post({"url": self.url, "token": self.key}, payload), (expected, code))
                redirect = factory.call_args.args[0]
                self.assertIsNone(redirect.redirect_request(None, None, 302, "", {}, "https://example.org"))
                req = opener.open.call_args.args[0]
                self.assertEqual((req.full_url, req.method), (self.url, "POST"))
                self.assertEqual(req.get_header("Authorization"), "Bearer " + self.key)
                self.assertEqual(req.get_header("Content-type"), "application/json")
                self.assertEqual(json.loads(req.data), payload)


if __name__ == "__main__":
    unittest.main()
