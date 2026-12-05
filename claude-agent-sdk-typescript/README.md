# Claude Agent SDK

A [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) agent with Hostino MCP as an HTTP server. `allowedTools` approves only `mcp__hostino__list_domains` and `mcp__hostino__list_services`.

## Run

```bash
npm install
ANTHROPIC_API_KEY=... HOSTINO_TOKEN=hst_pat_... node index.mjs
```

Environment variables: `ANTHROPIC_API_KEY` and `HOSTINO_TOKEN`.

See the [main README](../README.md) for how to create the Hostino token.
