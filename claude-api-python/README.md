# Claude API: MCP connector

Claude connects to Hostino MCP directly from the Claude API through the [MCP connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector), so you run no MCP client yourself.

- **Tools:** the `mcp_toolset` allowlist enables only `list_domains` and `list_services`.
- **Model:** `claude-opus-5-5`, with server-side fallbacks turned on (`fallbacks: "default"`).

## Run

```bash
pip install -r requirements.txt
ANTHROPIC_API_KEY=... HOSTINO_TOKEN=hst_pat_... python main.py
```

Environment variables: `ANTHROPIC_API_KEY` and `HOSTINO_TOKEN`.

See the [main README](../README.md) for how to create the Hostino token.
