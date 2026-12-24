![EVOLUX DATA](assets/banner.png)

# EVOLUX DATA: recipes for leads, documents and websites

EVOLUX DATA builds small, focused data tools on [Apify](https://apify.com/evolux-data) that **charge only for results**: a website where contacts were found, a page converted, a file saved. This repository has runnable examples, n8n templates and AI-agent setups that solve one job each, with the cost stated before you run anything.

## The tools

| | Tool | What you pay | |
|---|---|---|---|
| <img src="assets/website-contact-extractor.png" width="40"> | **Website Contact Extractor for Google Maps Leads** | $1.50 per 1,000 websites **with** contacts; websites with none are free | [Try it](https://apify.com/evolux-data/website-contact-extractor) |
| <img src="assets/document-to-markdown-ocr.png" width="40"> | **AI Document to Markdown + OCR** | $1.00 per 1,000 pages; $5.00 per 1,000 scanned (OCR) pages | [Try it](https://apify.com/evolux-data/document-to-markdown-ocr) |
| <img src="assets/website-seo-performance-audit.png" width="40"> | **Website SEO & Performance Auditor** | $5.00 per 1,000 pages audited | [Try it](https://apify.com/evolux-data/website-seo-performance-audit) |
| <img src="assets/dataset-merge-dedup.png" width="40"> | **Advanced Dataset Merge & Deduplication** | $0.25 per 1,000 items | [Try it](https://apify.com/evolux-data/dataset-merge-dedup) |
| <img src="assets/website-screenshot-pdf.png" width="40"> | **Website Screenshot & PDF Generator** | $1.00 per 1,000 files | [Try it](https://apify.com/evolux-data/website-screenshot-pdf) |

Every run also has an Apify start fee of $0.00005. All examples pass `maxTotalChargeUsd`, a hard cap on what a single run can cost.

**Docs:** [all tools and quick calls](docs/tools.md) · [n8n, Make & Zapier](docs/automation.md) · [AI agents via MCP](docs/ai-agents.md) · [honest cost comparison](docs/cost-comparison.md)

## Who uses this

- **Agencies and sales teams**: turn a Google Maps export into a contact list in minutes, paying only for companies where an email or phone was found.
- **AI and data teams**: feed PDFs, scans and Office files into RAG pipelines as clean Markdown chunks, with OCR only where it is needed.
- **SEO and web teams**: schedule weekly SEO + Core Web Vitals checks and screenshots of key pages, with a concrete fix per issue.
- **Developers**: call any tool from Python, plain HTTP, n8n, Make, Zapier or an MCP-capable AI agent.

**Data handling:** the tools work with public pages and files only and never log in to websites. The Contact Extractor respects robots.txt by default; the other tools open only the URLs you give them. Results stay in your own Apify account.

## Setup

```bash
git clone <this repo> && cd <this repo>/examples
export APIFY_TOKEN=...   # Apify Console > Settings > API & Integrations
python contacts_from_google_maps.py --offline   # try any recipe without an account
```

Python 3.9+, standard library only. Every script has an `--offline` mode that reads `examples/fixtures/` so you can see the output shape first. The fixtures are illustrative samples that use `.example` domains.

## 1. Google Maps leads: emails and phones

You scraped Google Maps and have 500 businesses with a website but no email. Pass the dataset ID; the website column is found automatically.

```bash
python contacts_from_google_maps.py --dataset <GOOGLE_MAPS_DATASET_ID> --max-charge 1
python contacts_from_google_maps.py --sites https://example.com https://python.org
```

Output (`leads_with_contacts.csv`, one row per company with contacts):

```
company,category,website,best_email,email_department,best_phone,contact_form,quality,source_page
Acme Bakery,Bakery,acme-bakery.example,sales@acme-bakery.example,sales,+14155550100,https://acme-bakery.example/contact,high,https://acme-bakery.example/contact
```

Each email keeps the page where it was published, and emails are MX-checked. Duplicate companies are merged before reading. The tool reads only public pages and respects robots.txt by default. Using the data for outreach is your responsibility under CAN-SPAM, GDPR and local law.

## 2. PDFs and scans to RAG chunks

```bash
python ocr_to_rag_chunks.py https://arxiv.org/pdf/1706.03762          # 15 pages, about $0.015
python ocr_to_rag_chunks.py https://example.com/scan.pdf --languages eng por
```

Output: `chunks.jsonl`, with one `{"source", "chunk", "ocrPages", "text"}` per line, ready for any embedding model. Tables come out as Markdown tables. In `auto` mode OCR runs only on pages without a text layer, so text pages are never billed as OCR.

## 3. Weekly SEO and Core Web Vitals check

```bash
python seo_weekly_check.py https://example.com https://example.com/pricing --threshold 80
```

```
https://example.com/pricing  overall 70 | seo 64 | perf 58 | LCP 4100 ms
   - [high] Missing meta description.  Fix: Add a 120-160 character meta description.
```

## n8n templates (experimental)

> **Experimental:** the workflow logic, expressions and Code nodes were tested with the sample data in `examples/fixtures`, but the templates have **not yet been imported and run in a real n8n installation**. Please test before using them in production and [open an issue](../../issues) if anything breaks.

Import from [`n8n/`](n8n/). Each has sticky notes with setup and cost.

- `google-maps-leads-add-emails-phones.json`
- `documents-to-rag-chunks-ocr.json`
- `weekly-seo-core-web-vitals-check.json` (schedule trigger)

Setup: create a **Header Auth** credential with Name `Authorization` and Value `Bearer <APIFY_TOKEN>`, then select it in the HTTP node. No tokens are stored in the JSON.

## Use from AI agents (MCP)

Every Apify Actor is also a tool for MCP clients such as Claude, Cursor and VS Code through Apify's hosted MCP server. To expose only these tools:

```
https://mcp.apify.com?tools=evolux-data/website-contact-extractor,evolux-data/document-to-markdown-ocr,evolux-data/website-seo-performance-audit
```

Add that URL as a remote MCP server in your client and sign in with your Apify account (OAuth). See [Apify MCP docs](https://docs.apify.com/mcp).

More: [docs/ai-agents.md](docs/ai-agents.md).

## What is (and is not) in this repo

This repository contains **client examples only**. The MIT license covers the example code, n8n templates, sample data and documentation in this repository. It does **not** cover the EVOLUX DATA name, logo and icons in `assets/`, or the EVOLUX DATA tools themselves, which run on Apify and whose source code is not published here. No API tokens or personal data are stored; scripts read `APIFY_TOKEN` from your environment.

## Support

Open an issue here or on the tool's **Issues** tab on Apify. All tools: https://apify.com/evolux-data

---

<sub>EVOLUX DATA · [apify.com/evolux-data](https://apify.com/evolux-data) · Not affiliated with Google, n8n, Make, Zapier or Anthropic.</sub>
