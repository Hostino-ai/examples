# LangChain

Loads the Hostino MCP tools with [langchain-mcp-adapters](https://github.com/langchain-ai/langchain-mcp-adapters), keeps `list_domains` and `list_services`, and runs them in a LangChain agent (`create_agent`). Swap `anthropic:claude-opus-5-5` for any model LangChain supports.

## Run

```bash
pip install -r requirements.txt
ANTHROPIC_API_KEY=... HOSTINO_TOKEN=hst_pat_... python main.py
```

Environment variables: `ANTHROPIC_API_KEY` and `HOSTINO_TOKEN`.

See the [main README](../README.md) for how to create the Hostino token.
