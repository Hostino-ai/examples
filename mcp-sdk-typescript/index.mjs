// Connect to Hostino MCP with the official MCP TypeScript SDK (no LLM needed):
// list the tools, then call list_domains and print the domains that expire soon.
//   HOSTINO_TOKEN=hst_pat_... node index.mjs
import { Client } from '@modelcontextprotocol/sdk/client/index.js'
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js'

const token = process.env.HOSTINO_TOKEN
if (!token) {
  console.error('Set HOSTINO_TOKEN: Hostino panel → API / MCP → API tokens (scopes domains:read, services:read).')
  process.exit(1)
}

// "/account" loads only the account area (services and domains); drop it to get every tool.
const transport = new StreamableHTTPClientTransport(new URL('https://mcp.hostino.ai/mcp/account'), {
  requestInit: { headers: { Authorization: `Bearer ${token}` } },
})
const client = new Client({ name: 'hostino-example', version: '1.0.0' })

try {
  await client.connect(transport)
  const { tools } = await client.listTools()
  console.log(`Connected. ${tools.length} tools: ${tools.map((t) => t.name).join(', ')}`)

  const result = await client.callTool({ name: 'list_domains', arguments: {} })
  if (result.isError) throw new Error(result.content?.[0]?.text || 'list_domains failed')
  const { domains = [] } = JSON.parse(result.content[0].text)
  const soon = domains.filter((d) => d.status === 'Active' && d.days_until_expiry !== null && d.days_until_expiry <= 60)
  console.log(soon.length ? 'Expiring in the next 60 days:' : 'No active domain expires in the next 60 days.')
  for (const d of soon) console.log(`  ${d.domain}  ${d.expires_on}  (${d.days_until_expiry} days)`)
} finally {
  await client.close()
}
