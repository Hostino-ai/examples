"""A LangChain agent that uses Hostino MCP through langchain-mcp-adapters.

    pip install -r requirements.txt
    ANTHROPIC_API_KEY=... HOSTINO_TOKEN=hst_pat_... python main.py
"""
import asyncio
import os
import sys

from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

QUESTION = "Which of my domains expire in the next 60 days? Also list my services with their next due date."


async def main() -> None:
    token = os.environ.get("HOSTINO_TOKEN")
    if not token:
        sys.exit("Set HOSTINO_TOKEN: Hostino panel -> API / MCP -> API tokens (scopes domains:read, services:read).")

    client = MultiServerMCPClient(
        {
            "hostino": {
                "transport": "streamable_http",
                "url": "https://mcp.hostino.ai/mcp/account",
                "headers": {"Authorization": f"Bearer {token}"},
            }
        }
    )
    tools = [t for t in await client.get_tools() if t.name in {"list_domains", "list_services"}]

    agent = create_agent(
        "anthropic:claude-opus-5-5",
        tools,
        system_prompt="Answer questions about the user's Hostino account using the tools. Be brief.",
    )
    result = await agent.ainvoke({"messages": [{"role": "user", "content": QUESTION}]})
    print(result["messages"][-1].text)


asyncio.run(main())
