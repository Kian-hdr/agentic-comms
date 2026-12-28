"""Private, headless submission and result correlation for named Grok Bot routines."""
import argparse
from contextlib import contextmanager
import hashlib
import hmac
import json
import os
from pathlib import Path
import re
import secrets
import sqlite3
import stat
import sys
import urllib.error
import urllib.parse
import urllib.request


MAX_TASK = 12_000
MAX_RESULT = 65_536
PROVIDERS = ("cursor.com", "cursor.sh", "x.ai", "grok.com", "grokbot.com")
TERMINAL = ("completed", "blocked", "failed")


class BridgeError(Exception):
    """A local configuration, input or correlation check failed."""


def bot_slug(value):
    if (not isinstance(value, str) or len(value) > 48
            or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value)):
        raise BridgeError("Select an explicit lowercase bot slug.")
    return value


def check_job_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{32}", value):
        raise BridgeError("Expected the original 32-character job ID.")


def credentials(url, token):
    if not isinstance(url, str) or len(url) > 4096 or not re.fullmatch(
            r"https://[A-Za-z0-9.-]+/[A-Za-z0-9/?&=._%+~-]+", url):
        raise BridgeError("Copy the HTTPS webhook URL from the intended routine.")
    parts = urllib.parse.urlsplit(url)
    host = parts.hostname or ""
    if (not parts.path.strip("/") or not any(host == p or host.endswith("." + p) for p in PROVIDERS)):
        raise BridgeError("Webhook host or path is outside the supported provider boundary.")
    match = isinstance(token, str) and re.fullmatch(
        r"(?:(?:Authorization:\s*)?Bearer\s+)?([A-Za-z0-9._~+/=-]{12,512})", token, re.I)
    if not match:
        raise BridgeError("Expected a routine key or bearer authorization header.")
    return {"url": parts._replace(netloc=host).geturl(), "token": match[1]}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def post(config, payload):
    """Send only to the registered URL. Never return a provider body or secret."""
    config = credentials(config["url"], config["token"])
    req = urllib.request.Request(
        config["url"], method="POST",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Authorization": "Bearer " + config["token"], "Content-Type": "application/json"},
    )
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=20) as response:
            code = response.status
    except urllib.error.HTTPError as error:
        code = error.code
        error.close()
    except (OSError, urllib.error.URLError):
        return "delivery_unknown", None
    if code == 200:
        return "accepted", code
    return ("provider_rejected" if 400 <= code < 500 else "delivery_unknown"), code


def check_private(info, directory=False):
    valid = stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode) and info.st_nlink == 1
    if not valid or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise BridgeError("Use an owner-only private directory or regular file.")


def private_directory(value, create=False):
    path = Path(value).expanduser()
    if not path.is_absolute():
        raise BridgeError("Use an absolute private directory path.")
    root = Path(__file__).resolve().parents[2]
    resolved = path.resolve()
    if root == resolved or root in resolved.parents:
        raise BridgeError("Keep credentials and result files outside the source checkout.")
    try:
        if create:
            path.mkdir(mode=0o700, parents=True, exist_ok=True)
        check_private(path.lstat(), directory=True)
    except OSError:
        raise BridgeError("The private directory is unavailable.") from None
    return resolved


def overlapping(a, b):
    return a == b or a in b.parents or b in a.parents


def read_envelope(raw):
    if isinstance(raw, str):
        raw = raw.encode("utf-8")
    if len(raw) > MAX_RESULT:
        raise BridgeError("Result exceeds the size limit.")
    def unique_keys(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise BridgeError("Result contains duplicate JSON fields.")
            obj[key] = value
        return obj
    try:
        result = json.loads(raw, object_pairs_hook=unique_keys)
        if not isinstance(result, dict):
            raise BridgeError("Expected one JSON result object.")
        return result
    except (ValueError, UnicodeError, RecursionError):
        raise BridgeError("Expected one JSON result object.") from None


def mounted_envelope(folder, job):
    # Recheck the original private mount before every read. No shared glob,
    # arbitrary result path, symlink traversal or FIFO is accepted.
    try:
        dir_fd = os.open(folder, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    except OSError:
        raise BridgeError("The original private result directory is unavailable.") from None
    try:
        check_private(os.fstat(dir_fd), directory=True)
        try:
            fd = os.open(job + ".json", os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=dir_fd)
        except FileNotFoundError:
            return None
        with os.fdopen(fd, "rb") as stream:
            check_private(os.fstat(stream.fileno()))
            return read_envelope(stream.read(MAX_RESULT + 1))
    except OSError:
        raise BridgeError("Cannot safely open the private result file.") from None
    finally:
        os.close(dir_fd)


def receipt(row):
    return {key: row[key] for key in ("bot", "job_id", "request_id", "status", "http_status", "after_job")}


class Bridge:
    def __init__(self, state=None):
        default = Path.home() / ".local/state/agentic-comms/grokbot"
        self.state = private_directory(state or os.environ.get("GROKBOT_STATE", default), create=True)
        self.database = self.state / "bridge.sqlite3"
        # Create with 0600 even if the user's umask would allow shared reads.
        fd = os.open(self.database, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
        try:
            check_private(os.fstat(fd))
        finally:
            os.close(fd)
        with self.connection() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS bots (
                    bot TEXT PRIMARY KEY, url TEXT UNIQUE NOT NULL, token TEXT NOT NULL, inbox TEXT UNIQUE
                );
                CREATE TABLE IF NOT EXISTS jobs (
                    job_id TEXT PRIMARY KEY, bot TEXT NOT NULL REFERENCES bots(bot), request_id TEXT NOT NULL,
                    fingerprint TEXT NOT NULL, nonce TEXT NOT NULL, after_job TEXT, status TEXT NOT NULL,
                    http_status INTEGER, result_status TEXT, answer TEXT, UNIQUE(bot, request_id)
                );
            """)

    @contextmanager
    def connection(self, write=False):
        db = sqlite3.connect(self.database, timeout=20)
        db.row_factory = sqlite3.Row
        try:
            db.execute("PRAGMA foreign_keys = ON")
            if write:
                db.execute("BEGIN IMMEDIATE")
            with db:
                yield db
        finally:
            db.close()

    def register(self, bot, url, token, inbox=None, replace=False):
        bot = bot_slug(bot)
        conf = credentials(url, token)
        url = conf["url"]
        folder = private_directory(inbox) if inbox is not None else None
        if folder and overlapping(self.state, folder):
            raise BridgeError("Keep the result directory separate from the bridge state.")
        with self.connection(write=True) as db:
            old = db.execute("SELECT * FROM bots WHERE bot=?", (bot,)).fetchone()
            for other in db.execute("SELECT url,inbox FROM bots WHERE bot<>?", (bot,)):
                if url == other["url"] or (folder and other["inbox"] and overlapping(folder, Path(other["inbox"]))):
                    raise BridgeError("Each bot needs its own routine and separate result directory.")
            if old:
                if not replace:
                    raise BridgeError("This bot is already registered.")
                if old["url"] != url or (folder and str(folder) != old["inbox"]):
                    raise BridgeError("Key rotation must keep the original endpoint and result directory.")
                db.execute("UPDATE bots SET token=? WHERE bot=?", (conf["token"], bot))
            else:
                db.execute("INSERT INTO bots VALUES (?,?,?,?)", (bot, url, conf["token"], str(folder) if folder else None))
        return {"bot": bot, "status": "configured"}

    @staticmethod
    def _binding(db, bot):
        row = db.execute("SELECT * FROM bots WHERE bot=?", (bot_slug(bot),)).fetchone()
        if row is None:
            raise BridgeError("This bot has no registered routine.")
        return row

    @staticmethod
    def _job(db, bot, job_id):
        check_job_id(job_id)
        row = db.execute("SELECT * FROM jobs WHERE bot=? AND job_id=?", (bot_slug(bot), job_id)).fetchone()
        if row is None:
            raise BridgeError("No matching job for the selected bot.")
        return row

    def bots(self):
        with self.connection() as db:
            return {"bots": [row["bot"] for row in db.execute("SELECT bot FROM bots ORDER BY bot")]}

    def status(self, bot):
        with self.connection() as db:
            row = self._binding(db, bot)
            if row["inbox"]:
                private_directory(row["inbox"])
            return {"bot": bot, "status": "configured", "result_route": "mount_or_import" if row["inbox"] else "import"}

    def jobs(self, bot):
        with self.connection() as db:
            self._binding(db, bot)
            rows = db.execute("SELECT * FROM jobs WHERE bot=? ORDER BY rowid DESC", (bot,))
            return {"bot": bot, "jobs": [receipt(row) for row in rows]}

    def submit(self, bot, task, request_id, after=None):
        bot = bot_slug(bot)
        if not isinstance(task, str) or not task.strip() or len(task.strip().encode()) > MAX_TASK:
            raise BridgeError("Task must contain 1 to 12,000 UTF-8 bytes.")
        task = task.strip()
        if not isinstance(request_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]{8,64}", request_id):
            raise BridgeError("Use a stable 8–64 character request ID of letters, digits, underscores or hyphens.")
        if after is not None:
            check_job_id(after)
        fingerprint = hashlib.sha256(json.dumps([bot, after, task], ensure_ascii=False).encode()).hexdigest()
        job_id = hashlib.sha256((bot + ":" + request_id).encode()).hexdigest()[:32]
        payload = {"protocol": f"grokbot-{bot}-v1", "job_id": job_id, "nonce": secrets.token_hex(16), "task": task}

        def replay(db):
            old = db.execute("SELECT * FROM jobs WHERE bot=? AND request_id=?", (bot, request_id)).fetchone()
            if old and old["fingerprint"] != fingerprint:
                raise BridgeError("Request ID already belongs to different input.")
            return receipt(old) if old else None

        with self.connection() as db:
            self._binding(db, bot)
            previous = replay(db)
        if previous:
            return previous
        if after:
            previous_result = self.result(bot, after)
            if previous_result["status"] != "completed":
                raise BridgeError("Follow-up requires a completed result for this bot.")
            answer = previous_result["answer"]
            if len(answer.encode()) + len(task.encode()) > MAX_TASK:
                raise BridgeError("Prior answer and new task exceed the payload limit.")
            payload["prior_answer"] = answer
        with self.connection(write=True) as db:
            binding = self._binding(db, bot)
            conf = {"url": binding["url"], "token": binding["token"]}
            previous = replay(db)
            if previous:
                return previous
            if binding["inbox"]:
                private_directory(binding["inbox"])
            # Persist the uncertain reservation before the first network byte.
            db.execute("""INSERT INTO jobs
                (job_id,bot,request_id,fingerprint,nonce,after_job,status)
                VALUES (?,?,?,?,?,?,'delivery_unknown')""",
                (job_id, bot, request_id, fingerprint, payload["nonce"], after))
        state, code = post(conf, payload)
        with self.connection(write=True) as db:
            # A trusted reply can arrive while the POST is completing. Conflicting
            # transport evidence stays uncertain; the correlated reply is retained.
            row = self._job(db, bot, job_id)
            if state == "provider_rejected" and row["result_status"]:
                state = "delivery_unknown"
            db.execute("UPDATE jobs SET status=?,http_status=? WHERE job_id=?", (state, code, job_id))
            return receipt(self._job(db, bot, job_id))

    def result(self, bot, job_id):
        with self.connection() as db:
            row = self._job(db, bot, job_id)
            inbox = self._binding(db, bot)["inbox"]
        if row["result_status"]:
            return {"bot": bot, "job_id": job_id, "status": row["result_status"], "answer": row["answer"]}
        if row["status"] == "provider_rejected":
            return {"bot": bot, "job_id": job_id, "status": "provider_rejected"}
        if inbox:
            envelope = mounted_envelope(inbox, job_id)
            if envelope is not None:
                return self.import_result(bot, job_id, envelope)
        return {"bot": bot, "job_id": job_id, "status": "pending", "delivery_status": row["status"]}

    def import_result(self, bot, job_id, envelope):
        if isinstance(envelope, (bytes, str)):
            envelope = read_envelope(envelope)
        if not isinstance(envelope, dict) or len(json.dumps(envelope, ensure_ascii=False, separators=(",", ":")).encode()) > MAX_RESULT:
            raise BridgeError("Expected a bounded JSON result object.")
        with self.connection(write=True) as db:
            row = self._job(db, bot, job_id)
            nonce = envelope.get("nonce")
            if (row["status"] == "provider_rejected" or envelope.get("bot", bot) != bot
                    or envelope.get("protocol") != f"grokbot-{bot}-v1" or envelope.get("job_id") != job_id
                    or not isinstance(nonce, str) or not hmac.compare_digest(nonce.encode(), row["nonce"].encode())):
                raise BridgeError("Result does not match the selected bot and original submission.")
            state, answer = envelope.get("status"), envelope.get("answer")
            if state not in TERMINAL or not isinstance(answer, str) or not answer.strip():
                raise BridgeError("Expected a terminal status and nonempty answer.")
            if row["result_status"] and (row["result_status"] != state or row["answer"] != answer):
                raise BridgeError("A different terminal result is already recorded.")
            db.execute("UPDATE jobs SET result_status=?,answer=? WHERE job_id=?", (state, answer, job_id))
        return {"bot": bot, "job_id": job_id, "status": state, "answer": answer}


def command():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("bots")
    for name in ("configure", "status", "jobs", "submit", "result", "import-result"):
        p = sub.add_parser(name)
        p.add_argument("--bot", required=True)
        if name == "configure":
            p.add_argument("--inbox")
            p.add_argument("--replace", action="store_true", help="Rotate the key on the same routine.")
        if name == "submit":
            p.add_argument("--request-id", required=True)
            p.add_argument("--after")
        if name in ("result", "import-result"):
            p.add_argument("--job", required=True)
    args = parser.parse_args()
    bridge = Bridge()
    if args.command == "bots":
        return bridge.bots()
    if args.command == "configure":
        if sys.stdin.isatty():
            raise BridgeError("Pipe the webhook URL and key on separate lines using private stdin.")
        raw = sys.stdin.buffer.read(5201)
        lines = raw.decode().splitlines()
        if len(raw) > 5200 or len(lines) != 2:
            raise BridgeError("Expected two bounded lines on private stdin.")
        return bridge.register(args.bot, *lines, inbox=args.inbox, replace=args.replace)
    if args.command == "submit":
        raw = sys.stdin.buffer.read(MAX_TASK + 2)
        if len(raw) > MAX_TASK + 1 or len(raw.rstrip(b"\n")) > MAX_TASK:
            raise BridgeError("Task input exceeds the size limit.")
        return bridge.submit(args.bot, raw.decode(), args.request_id, args.after)
    if args.command == "import-result":
        result = bridge.import_result(args.bot, args.job, sys.stdin.buffer.read(MAX_RESULT + 1))
        return {key: value for key, value in result.items() if key != "answer"}
    if args.command == "result":
        return bridge.result(args.bot, args.job)
    return getattr(bridge, args.command)(args.bot)


if __name__ == "__main__":
    try:
        print(json.dumps(command(), ensure_ascii=True))
    except BridgeError as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        sys.exit(2)
    except (OSError, UnicodeError, sqlite3.Error):
        print('{"error":"Private bridge storage, transport or input is unavailable."}', file=sys.stderr)
        sys.exit(2)
