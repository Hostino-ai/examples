# Vercel AI SDK

Loads the Hostino MCP tools with `createMCPClient` from `@ai-sdk/mcp`, passes `list_domains` and `list_services` to `generateText`, and lets the model call them for up to five steps. Swap the model provider for any AI SDK provider.

## Run

```bash
npm install
ANTHROPIC_API_KEY=... HOSTINO_TOKEN=hst_pat_... node index.mjs
```

Environment variables: `ANTHROPIC_API_KEY` and `HOSTINO_TOKEN`.

See the [main README](../README.md) for how to create the Hostino token.
