// A Claude Agent SDK agent that uses Hostino MCP. Only the two read-only Hostino tools are allowed.
//   npm install
//   ANTHROPIC_API_KEY=... HOSTINO_TOKEN=hst_pat_... node index.mjs
import { query } from '@anthropic-ai/claude-agent-sdk'

const token = process.env.HOSTINO_TOKEN
if (!token) {
  console.error('Set HOSTINO_TOKEN: Hostino panel → API / MCP → API tokens (scopes domains:read, services:read).')
  process.exit(1)
}

const QUESTION = 'Which of my domains expire in the next 60 days? Also list my services with their next due date.'

for await (const message of query({
  prompt: QUESTION,
  options: {
    model: 'claude-opus-5-5',
    mcpServers: {
      hostino: {
        type: 'http',
        url: 'https://mcp.hostino.ai/mcp/account',
        headers: { Authorization: `Bearer ${token}` },
      },
    },
    allowedTools: ['mcp__hostino__list_domains', 'mcp__hostino__list_services'],
  },
})) {
  if (message.type === 'result') {
    console.log(message.subtype === 'success' ? message.result : `Agent stopped: ${message.subtype}`)
  }
}
