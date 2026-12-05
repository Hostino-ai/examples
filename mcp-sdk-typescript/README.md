# Official MCP TypeScript SDK

Connects to Hostino MCP over Streamable HTTP with no LLM involved: lists the tools, calls `list_domains` and prints the active domains that expire within 60 days. Use it as the base for scripts and integrations.

## Run

```bash
npm install
HOSTINO_TOKEN=hst_pat_... node index.mjs
```

Environment variables: `HOSTINO_TOKEN` (scopes `domains:read`, `services:read`).

See the [main README](../README.md) for how to create the Hostino token.
