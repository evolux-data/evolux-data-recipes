# Using the tools from AI agents (MCP)

Every Apify Actor is also a tool on Apify's hosted MCP server. Add **one** of these URLs as a remote MCP server in your client and sign in with your Apify account (OAuth); no token goes into the config.

All five tools:

```
https://mcp.apify.com?tools=evolux-data/website-contact-extractor,evolux-data/document-to-markdown-ocr,evolux-data/website-seo-performance-audit,evolux-data/dataset-merge-dedup,evolux-data/website-screenshot-pdf
```

Only one, e.g. contacts:

```
https://mcp.apify.com?tools=evolux-data/website-contact-extractor
```

## Clients

- **Claude** (claude.ai, Claude Desktop, Claude Code): add a custom connector / remote MCP server with the URL above.
- **Cursor, VS Code, Windsurf and other MCP clients**: add it to the MCP servers config:

```json
{ "mcpServers": { "evolux-data": { "url": "https://mcp.apify.com?tools=evolux-data/website-contact-extractor" } } }
```

- **ChatGPT, Gemini and other assistants** that support remote MCP servers: use the same URL where the client allows custom MCP connectors. Check your client's current documentation.

## Example prompts

- "Here is my Apify dataset `<ID>` of Google Maps dentists in Austin. Find their emails and phones, keep only the sales or general inbox, and give me a CSV."
- "Convert https://arxiv.org/pdf/1706.03762 to Markdown and summarise section 3. Keep the tables."
- "Audit these 5 landing pages on mobile and list the 3 fixes with the biggest impact."

The agent sees each tool's input schema and price before it runs, and every run is billed to your Apify account. Set a max cost in your prompt ("spend at most $0.20").

Official docs: https://docs.apify.com/mcp
