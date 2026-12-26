"""Local example for bots sharing one SQLite file. Call only from an authorized host."""
import sqlite3
from contextlib import contextmanager


@contextmanager
def transaction(path):
    db = sqlite3.connect(path, timeout=5)
    try:
        db.execute("BEGIN IMMEDIATE")
        db.execute("""CREATE TABLE IF NOT EXISTS owners (
            channel TEXT, account TEXT, thread TEXT, role TEXT, revision INTEGER,
            PRIMARY KEY (channel, account, thread))""")
        db.execute("""CREATE TABLE IF NOT EXISTS replies (
            channel TEXT, account TEXT, thread TEXT, message TEXT, receipt TEXT,
            PRIMARY KEY (channel, account, thread, message))""")
        yield db
        db.commit()
    finally:
        db.close()


def claim(path, conversation, role):
    """Return the current ownership revision or None when another role owns it."""
    with transaction(path) as db:
        db.execute("INSERT OR IGNORE INTO owners VALUES (?, ?, ?, ?, 1)",
                   (*conversation, role))
        return db.execute(
            "SELECT revision FROM owners WHERE channel=? AND account=? AND thread=? AND role=?",
            (*conversation, role),
        ).fetchone()


def transfer(path, conversation, role, revision, successor):
    with transaction(path) as db:
        pending = db.execute(
            "SELECT 1 FROM replies WHERE channel=? AND account=? AND thread=? AND receipt IS NULL",
            conversation,
        ).fetchone()
        if pending:
            return False
        updated = db.execute(
            """UPDATE owners SET role=?, revision=revision+1
               WHERE channel=? AND account=? AND thread=? AND role=? AND revision=?""",
            (successor, *conversation, role, revision),
        )
        return updated.rowcount == 1


def reserve(path, conversation, role, revision, message):
    """Reserve once immediately before dispatch. No automatic takeover on a timeout."""
    with transaction(path) as db:
        result = db.execute(
            """INSERT OR IGNORE INTO replies
               SELECT channel, account, thread, ?, NULL FROM owners
               WHERE channel=? AND account=? AND thread=? AND role=? AND revision=?
               AND NOT EXISTS (SELECT 1 FROM replies
                   WHERE channel=? AND account=? AND thread=? AND receipt IS NULL)""",
            (message, *conversation, role, revision, *conversation),
        )
        return result.rowcount == 1


def record_receipt(path, conversation, message, receipt):
    if not receipt:
        raise ValueError("Resolve uncertain delivery through provider history.")
    with transaction(path) as db:
        result = db.execute(
            """UPDATE replies SET receipt=? WHERE channel=? AND account=? AND thread=?
               AND message=? AND receipt IS NULL""",
            (receipt, *conversation, message),
        )
        return result.rowcount == 1
