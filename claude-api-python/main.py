"""Ask Claude about your Hostino account through the Claude API MCP connector.

Claude's servers connect to Hostino MCP directly; only the two read-only tools are enabled.

    pip install -r requirements.txt
    ANTHROPIC_API_KEY=... HOSTINO_TOKEN=hst_pat_... python main.py
"""
import os
import sys

import anthropic

QUESTION = "Which of my domains expire in the next 60 days? Also list my services with their next due date."

token = os.environ.get("HOSTINO_TOKEN")
if not token:
    sys.exit("Set HOSTINO_TOKEN: Hostino panel -> API / MCP -> API tokens (scopes domains:read, services:read).")

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY

try:
    response = client.beta.messages.create(
        model="claude-opus-5-5",
        max_tokens=16000,
        betas=["mcp-client-2025-11-20", "server-side-fallback-2026-07-01"],
        fallbacks="default",  # if the model declines, the API retries on a fallback model in the same call
        mcp_servers=[
            {
                "type": "url",
                "url": "https://mcp.hostino.ai/mcp/account",
                "name": "hostino",
                "authorization_token": token,
            }
        ],
        tools=[
            {
                "type": "mcp_toolset",
                "mcp_server_name": "hostino",
                "default_config": {"enabled": False},  # allowlist: only the tools below
                "configs": {"list_domains": {"enabled": True}, "list_services": {"enabled": True}},
            }
        ],
        messages=[{"role": "user", "content": QUESTION}],
    )
except anthropic.AuthenticationError:
    sys.exit("The Anthropic API key is missing or invalid.")
except anthropic.RateLimitError:
    sys.exit("Rate limited by the Claude API; try again in a moment.")
except anthropic.APIStatusError as e:
    sys.exit(f"Claude API error {e.status_code}: {e.message}")
except anthropic.APIConnectionError:
    sys.exit("Could not reach the Claude API.")

if response.stop_reason == "refusal":
    sys.exit("The request was declined.")

for block in response.content:
    if block.type == "mcp_tool_use":
        print(f"[Claude called hostino.{block.name}]")
    elif block.type == "text":
        print(block.text)
