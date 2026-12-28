"""Integration tests with real MCP stdio clients and a loopback-only fake routine."""
import asyncio
import json
import os
import sys
import tempfile
import threading
import unittest
from contextlib import asynccontextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

import bridge


HERE = Path(__file__).resolve().parent
TOKEN = "fixture-only-bearer-00000000"
HOOK = "private-fixture-hook"
ALPHA_URL = f"https://fixture.grok.com/{HOOK}"
BETA_URL = "https://fixture.grok.com/another-fixture-hook"


class Routine(BaseHTTPRequestHandler):
    def do_POST(self):
        payload = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.requests.append((self.headers.get("Authorization"), payload))
        if self.server.drop_response:
            self.server.release.wait(timeout=2)
            self.close_connection = True
            return
        self.send_response(self.server.code)
        if self.server.code in (301, 302, 307, 308):
            self.send_header("Location", "/redirect-target")
        self.end_headers()
        if self.server.code >= 400:
            self.wfile.write(b"fixture-provider-body-private")

    def log_message(self, *_):
        pass


class StdioChecks(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        base = Path(temporary.name)
        self.state = base / "state"
        self.inbox = base / "alpha-replies"
        self.inbox.mkdir(mode=0o700)
        self.bridge = bridge.Bridge(self.state)
        self.bridge.register("alpha", ALPHA_URL, TOKEN, str(self.inbox))
        self.bridge.register("beta", BETA_URL, "fixture-only-bearer-11111111")

    @asynccontextmanager
    async def client(self, receiver=None):
        env = {"GROKBOT_STATE": str(self.state)}
        args = [str(HERE / "server.py")]
        if receiver:
            env["FIXTURE_PORT"] = str(receiver.server_port)
            args = [__file__, "--fixture-stdio"]
        params = StdioServerParameters(command=sys.executable, args=args, env=env)
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                yield session

    def receiver(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), Routine)
        server.requests = []
        server.code = 200
        server.drop_response = False
        server.release = threading.Event()
        worker = threading.Thread(target=server.serve_forever, daemon=True)
        worker.start()
        self.addCleanup(server.server_close)
        self.addCleanup(worker.join)
        self.addCleanup(server.shutdown)
        self.addCleanup(server.release.set)
        return server

    async def call(self, session, name, args=None, *, error=False):
        result = await session.call_tool("grokbot_" + name, args or {})
        text = result.content[0].text
        self.assertNotIn(TOKEN, text)
        self.assertNotIn(HOOK, text)
        self.assertNotIn("fixture-provider-body-private", text)
        self.assertEqual(bool(result.isError), error, text)
        return text if error else json.loads(text)

    def write_reply(self, job, envelope):
        path = self.inbox / (job + ".json")
        temporary = path.with_suffix(".tmp")
        temporary.write_text(json.dumps(envelope), encoding="utf-8")
        temporary.chmod(0o600)
        temporary.replace(path)

    async def test_real_entrypoint_and_schema(self):
        async with self.client() as session:
            tools = {tool.name: tool for tool in (await session.list_tools()).tools}
            self.assertEqual(set(tools), {"grokbot_" + name for name in
                ("list_bots", "doctor", "list_jobs", "submit_task", "get_result")})
            for name, tool in tools.items():
                if name != "grokbot_list_bots":
                    self.assertIn("bot", tool.inputSchema["required"])
            inventory = await self.call(session, "list_bots")
            self.assertIn("alpha", json.dumps(inventory))
            await self.call(session, "doctor", {"bot": "alpha"})
            self.assertEqual((await self.call(session, "list_jobs", {"bot": "alpha"}))["jobs"], [])
            await self.call(session, "get_result", {"job_id": "a" * 32}, error=True)
            await self.call(session, "get_result", {"bot": "alpha", "job_id": "invalid"}, error=True)

    async def test_verified_reply_wait_restart_and_continuation(self):
        routine = self.receiver()
        args = {"bot": "alpha", "task": "Summarize the fictional sample.", "request_id": "fixture_task_001"}
        async with self.client(routine) as session:
            receipt = await self.call(session, "submit_task", args)
            job = receipt["job_id"]
            auth, payload = routine.requests[0]
            self.assertEqual(auth, "Bearer " + TOKEN)
            self.assertEqual(payload["job_id"], job)
            read = {"bot": "alpha", "job_id": job}
            self.assertEqual((await self.call(session, "get_result", read))["status"], "pending")
            self.assertEqual((await self.call(session, "submit_task", args))["job_id"], job)
            await self.call(session, "submit_task", dict(args, task="Different task."), error=True)
            await self.call(session, "get_result", dict(read, bot="beta"), error=True)
            reply = {key: payload[key] for key in ("protocol", "job_id", "nonce")}
            reply.update(bot="alpha", status="completed", answer="The fictional indicator is blue.")
            # Correlation failures must never end up in the verified reply cache.
            for field, wrong in (("job_id", "e" * 32), ("nonce", "e" * 32), ("bot", "beta")):
                with self.subTest(field=field):
                    with self.assertRaises(bridge.BridgeError):
                        self.bridge.import_result("alpha", job, dict(reply, **{field: wrong}))
            asyncio.get_running_loop().call_later(0.1, self.write_reply, job, reply)
            result = await self.call(session, "get_result", dict(read, wait_seconds=2))
            self.assertEqual(result["answer"], reply["answer"])
            self.assertNotIn(payload["nonce"], json.dumps([receipt, result]))
            self.assertEqual(len(routine.requests), 1)

        # A fresh process reads the cached answer even after the inbox copy moves.
        (self.inbox / (job + ".json")).unlink(missing_ok=True)
        async with self.client(routine) as session:
            self.assertEqual((await self.call(session, "get_result", read))["answer"], reply["answer"])
            follow = dict(args, request_id="fixture_task_002", after_job_id=job, task="Which color was recorded?")
            await self.call(session, "submit_task", dict(follow, bot="beta"), error=True)
            next_job = await self.call(session, "submit_task", follow)
            self.assertNotEqual(next_job["job_id"], job)
            self.assertEqual(len(routine.requests), 2)
            self.assertEqual(routine.requests[1][1]["prior_answer"], reply["answer"])
            jobs = await self.call(session, "list_jobs", {"bot": "alpha", "limit": 1})
            self.assertEqual(len(jobs["jobs"]), 1)
            self.assertEqual(jobs["next_offset"], 1)
            self.assertNotIn(args["task"], json.dumps(jobs))
            self.assertNotIn(payload["nonce"], json.dumps(jobs))
            self.assertEqual((await self.call(session, "list_jobs", {"bot": "beta"}))["jobs"], [])

    async def test_uncertain_delivery_replay(self):
        routine = self.receiver()
        routine.drop_response = True
        args = {"bot": "alpha", "task": "Run the second fictional sample.", "request_id": "fixture_unknown_1"}
        async with self.client(routine) as session:
            first = await self.call(session, "submit_task", args)
            self.assertIn("delivery_unknown", first.values())
        async with self.client(routine) as session:
            second = await self.call(session, "submit_task", args)
            self.assertEqual(second["job_id"], first["job_id"])
            pending = await self.call(session, "get_result", {"bot": "alpha", "job_id": first["job_id"]})
            self.assertEqual(pending["status"], "pending")
            self.assertEqual(len(routine.requests), 1)

    async def test_real_transport_dispositions(self):
        routine = self.receiver()
        async with self.client(routine) as session:
            for index, (code, state) in enumerate(((200, "accepted"), (403, "provider_rejected"),
                                                   (503, "delivery_unknown"), (302, "delivery_unknown"),
                                                   (307, "delivery_unknown")), start=1):
                with self.subTest(http_status=code):
                    routine.code = code
                    args = {"bot": "alpha", "task": f"Fictional request {index}.",
                            "request_id": f"fixture_http_{code}"}
                    receipt = await self.call(session, "submit_task", args)
                    self.assertEqual((receipt["status"], receipt["http_status"]), (state, code))
                    self.assertEqual(len(routine.requests), index)
                    self.assertEqual(routine.requests[-1][1]["task"], args["task"])
                    self.assertEqual((await self.call(session, "submit_task", args))["job_id"], receipt["job_id"])
                    self.assertEqual(len(routine.requests), index)
                    if state == "provider_rejected":
                        result = await self.call(session, "get_result", {"bot": "alpha", "job_id": receipt["job_id"]})
                        self.assertEqual(result["status"], "provider_rejected")

    async def test_private_state_permissions_checked_on_startup(self):
        self.state.chmod(0o755)
        try:
            async with self.client() as session:
                await self.call(session, "list_bots", error=True)
        finally:
            self.state.chmod(0o700)

    def test_registration_rejects_unsafe_urls(self):
        for url in ("http://fixture.grok.com/task", "https://user:pass@fixture.grok.com/task",
                    "https://hooks.example/task"):
            with self.subTest(url=url), self.assertRaises(bridge.BridgeError):
                self.bridge.register("invalid", url, TOKEN)


def fixture_server():
    from urllib.request import OpenerDirector, Request

    import server

    original_open = OpenerDirector.open

    def local_open(opener, request, *args, **kwargs):
        # Exercise the production serialization, headers and receipt handling.
        # This test process's only transport is an explicit loopback receiver.
        if request.full_url not in (ALPHA_URL, BETA_URL):
            raise AssertionError("Unexpected destination in the test transport")
        port = int(os.environ["FIXTURE_PORT"])
        fixture = Request(f"http://127.0.0.1:{port}/fixture", data=request.data,
                          headers=dict(request.header_items()), method=request.get_method())
        return original_open(opener, fixture, timeout=0.2)

    with patch.object(OpenerDirector, "open", local_open):
        server.mcp.run(transport="stdio")


if __name__ == "__main__":
    if sys.argv[1:] == ["--fixture-stdio"]:
        fixture_server()
    else:
        unittest.main()
