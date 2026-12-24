# Automation tutorials: n8n, Make, Zapier

## n8n (templates in `/n8n`)

> **Experimental:** tested with sample data, not yet run in a real n8n installation.

1. In n8n: **Workflows → Import from file** and pick a JSON from `/n8n`.
2. **Credentials → New → Header Auth**: Name `Authorization`, Value `Bearer <your Apify token>`. Call it `Apify API token`.
3. Open the **HTTP Request** node and select that credential.
4. Edit the **Settings** node (dataset ID, file URL or pages, and `maxChargeUsd`, a hard cost cap per run).
5. Run it once by hand, then connect Google Sheets, Slack, a CRM or a vector store after the last node.

| Template | Trigger | Output |
|---|---|---|
| `google-maps-leads-add-emails-phones.json` | Manual | One row per company with email, department, phone, contact form, source page |
| `documents-to-rag-chunks-ocr.json` | Manual | One item per Markdown chunk (`source`, `chunk`, `text`), ready for embeddings |
| `weekly-seo-core-web-vitals-check.json` | Every Monday 08:00 | Only pages below your score threshold, with high/medium fixes |

The templates call `run-sync-get-dataset-items`, which waits up to 5 minutes. For large jobs, use the official Apify n8n node ("Run Actor" + "Get dataset items") instead.

## Make and Zapier

Both have an official **Apify** app:

1. Action **Run an Actor**: Actor = `evolux-data/website-contact-extractor` (or any of the five), input = the same JSON as in the examples.
2. Add the Apify action that reads the run's **dataset items** (names differ slightly between Make and Zapier).
3. Map fields to Google Sheets, HubSpot, Airtable or email.

## Plain HTTP (any tool)

```bash
curl -X POST "https://api.apify.com/v2/acts/evolux-data~website-seo-performance-audit/run-sync-get-dataset-items?maxTotalChargeUsd=0.05" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"urls":[{"url":"https://example.com"}],"device":"mobile"}'
```
