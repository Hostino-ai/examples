# Hostino MCP examples

Connect AI agents and apps to your [Hostino](https://www.hostino.ai) account through the [Hostino MCP server](https://github.com/Hostino-ai/hostino-mcp) (`https://mcp.hostino.ai/mcp`).

Every example asks the same read-only question and only enables two tools (`list_domains`, `list_services`):

> Which of my domains expire in the next 60 days? Also list my services with their next due date.

| Example | Framework | Language | Model key needed |
|---|---|---|---|
| [`mcp-sdk-typescript`](mcp-sdk-typescript) | Official MCP TypeScript SDK (no LLM) | JavaScript | none |
| [`claude-api-python`](claude-api-python) | Claude API, MCP connector | Python | `ANTHROPIC_API_KEY` |
| [`claude-agent-sdk-typescript`](claude-agent-sdk-typescript) | Claude Agent SDK | JavaScript | `ANTHROPIC_API_KEY` |
| [`openai-agents-python`](openai-agents-python) | OpenAI Agents SDK | Python | `OPENAI_API_KEY` |
| [`langchain-python`](langchain-python) | LangChain + langchain-mcp-adapters | Python | `ANTHROPIC_API_KEY` |
| [`vercel-ai-sdk`](vercel-ai-sdk) | Vercel AI SDK | JavaScript | `ANTHROPIC_API_KEY` |

## Get a Hostino token

1. Open the [Hostino panel](https://panel.hostino.ai), then **API / MCP → API tokens → New token**.
2. Give it only what the example needs: **domains:read** and **services:read**.
3. Copy the token (`hst_pat_…`) and export it:

```bash
export HOSTINO_TOKEN=hst_pat_...
```

Keep tokens out of code and repositories, and revoke them in the panel when you no longer need them. API tokens can never pay, confirm purchases or open cPanel.

## Good to know

- **Fewer tools:** `https://mcp.hostino.ai/mcp/account` loads only the account area. Use other areas, such as `/mcp/dns,ssl` or `/mcp/deploy`, or the plain `/mcp` for all 97 tools ([list](https://github.com/Hostino-ai/hostino-mcp/blob/main/TOOLS.md)).
- **Write tools:** tools that change things need the matching write permission, for example `dns:write`.
- **Confirmation:** purchases, payments, domain renewals and creating or removing GPU pods also need a confirmation phrase typed by the account owner.
- **Human in the loop:** keep a human in the loop for anything that changes the account.
- **Interactive tools:** Claude, ChatGPT, Cursor and Claude Code connect with browser sign-in (OAuth) instead of a token; see [hostino-mcp](https://github.com/Hostino-ai/hostino-mcp#connect).

## License

[MIT](LICENSE)
