// Vercel AI SDK: load the Hostino MCP tools and let the model call them.
//   npm install
//   ANTHROPIC_API_KEY=... HOSTINO_TOKEN=hst_pat_... node index.mjs
import { generateText, stepCountIs } from 'ai'
import { createMCPClient } from '@ai-sdk/mcp'
import { anthropic } from '@ai-sdk/anthropic'

const token = process.env.HOSTINO_TOKEN
if (!token) {
  console.error('Set HOSTINO_TOKEN: Hostino panel → API / MCP → API tokens (scopes domains:read, services:read).')
  process.exit(1)
}

const QUESTION = 'Which of my domains expire in the next 60 days? Also list my services with their next due date.'

const mcp = await createMCPClient({
  transport: { type: 'http', url: 'https://mcp.hostino.ai/mcp/account', headers: { Authorization: `Bearer ${token}` } },
})
try {
  const all = await mcp.tools()
  const tools = { list_domains: all.list_domains, list_services: all.list_services }
  const { text } = await generateText({
    model: anthropic('claude-opus-5-5'),
    tools,
    stopWhen: stepCountIs(5),
    system: "Answer questions about the user's Hostino account using the tools. Be brief.",
    prompt: QUESTION,
  })
  console.log(text)
} finally {
  await mcp.close()
}
