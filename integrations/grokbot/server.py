"""Named Grok Bot tools for a local MCP client using stdio."""
import asyncio
from typing import Annotated

from mcp.server.fastmcp import FastMCP
from pydantic import Field

from bridge import Bridge

Bot = Annotated[str, Field(pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$", max_length=48)]
Job = Annotated[str, Field(pattern=r"^[0-9a-f]{32}$")]
Request = Annotated[str, Field(pattern=r"^[A-Za-z0-9_-]{8,64}$")]
READ = {"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": False}
SUBMIT = {"readOnlyHint": False, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True}

mcp = FastMCP("grokbot", log_level="WARNING", instructions=(
    "Select the exact registered bot for each operation. Configure credentials separately using "
    "the local CLI. Keep each request_id stable across retries. A delivery receipt records "
    "submission. Use grokbot_get_result for the correlated answer. Never submit again to poll."
))


@mcp.tool(annotations=READ)
async def grokbot_list_bots() -> dict:
    """List locally registered bot names. Registration describes local configuration."""
    return await asyncio.to_thread(Bridge().bots)


@mcp.tool(annotations=READ)
async def grokbot_doctor(bot: Bot) -> dict:
    """Check the selected bot's local configuration without contacting the provider."""
    return await asyncio.to_thread(Bridge().status, bot)


@mcp.tool(annotations=READ)
async def grokbot_list_jobs(
    bot: Bot,
    limit: Annotated[int, Field(ge=1, le=100)] = 20,
    offset: Annotated[int, Field(ge=0)] = 0,
) -> dict:
    """Recover job IDs and delivery states for this bot. Results exclude prompts and credentials."""
    result = await asyncio.to_thread(Bridge().jobs, bot)
    jobs = result["jobs"]
    end = offset + limit
    return {"bot": bot, "jobs": jobs[offset:end], "next_offset": end if end < len(jobs) else None}


@mcp.tool(annotations=SUBMIT)
async def grokbot_submit_task(
    bot: Bot, task: Annotated[str, Field(min_length=1, max_length=12000)],
    request_id: Request, after_job_id: Job | None = None,
) -> dict:
    """Submit one task to its named bot. For a follow-up, pass its completed prior job in after_job_id.

    Choose a fresh request_id per distinct task and reuse it for every retry of that exact task.
    Leave unresolved deliveries on the original job. This tool invokes the configured remote routine.
    """
    if not task.strip() or len(task.encode("utf-8")) > 12000:
        raise ValueError("A task must contain 1 to 12,000 UTF-8 bytes.")
    return await asyncio.to_thread(Bridge().submit, bot, task, request_id, after_job_id)


@mcp.tool(annotations=READ)
async def grokbot_get_result(
    bot: Bot, job_id: Job, wait_seconds: Annotated[int, Field(ge=0, le=30)] = 0,
) -> dict:
    """Read an existing job's correlated answer. Optionally wait up to 30 seconds for its reply."""
    bridge = Bridge()
    clock = asyncio.get_running_loop()
    deadline = clock.time() + wait_seconds
    while True:
        record = await asyncio.to_thread(bridge.result, bot, job_id)
        remaining = deadline - clock.time()
        if record["status"] != "pending" or remaining <= 0:
            return record
        await asyncio.sleep(min(0.25, remaining))


if __name__ == "__main__":
    mcp.run(transport="stdio")
