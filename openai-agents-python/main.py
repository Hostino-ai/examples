"""An OpenAI Agents SDK agent that uses Hostino MCP (Streamable HTTP).

    pip install -r requirements.txt
    OPENAI_API_KEY=... HOSTINO_TOKEN=hst_pat_... python main.py
"""
import asyncio
import os
import sys

from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp, create_static_tool_filter

QUESTION = "Which of my domains expire in the next 60 days? Also list my services with their next due date."


async def main() -> None:
    token = os.environ.get("HOSTINO_TOKEN")
    if not token:
        sys.exit("Set HOSTINO_TOKEN: Hostino panel -> API / MCP -> API tokens (scopes domains:read, services:read).")

    async with MCPServerStreamableHttp(
        name="hostino",
        params={"url": "https://mcp.hostino.ai/mcp/account", "headers": {"Authorization": f"Bearer {token}"}},
        cache_tools_list=True,
        tool_filter=create_static_tool_filter(allowed_tool_names=["list_domains", "list_services"]),
    ) as hostino:
        agent = Agent(
            name="Hostino assistant",
            instructions="Answer questions about the user's Hostino account using the hostino tools. Be brief.",
            mcp_servers=[hostino],
        )
        result = await Runner.run(agent, QUESTION)
        print(result.final_output)


asyncio.run(main())
