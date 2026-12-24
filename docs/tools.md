# The five EVOLUX DATA tools

All tools run on [Apify](https://apify.com/evolux-data), charge per result (pay-per-event) and add a $0.00005 start fee per run. Failed items are not charged. Set **Maximum cost per run** (or `maxTotalChargeUsd` in the API) to cap any run.

| Tool | Best for | Price | Link |
|---|---|---|---|
| ![](../assets/website-contact-extractor.png) **Website Contact Extractor for Google Maps Leads** | Emails & phones for Google Maps leads, CSV/Excel lists or URL lists | $1.50 / 1,000 websites **with** contacts | [Open](https://apify.com/evolux-data/website-contact-extractor) |
| ![](../assets/document-to-markdown-ocr.png) **AI Document to Markdown + OCR** | PDFs, scans, images, DOCX → Markdown + RAG chunks | $1.00 / 1,000 pages; $5.00 / 1,000 OCR pages | [Open](https://apify.com/evolux-data/document-to-markdown-ocr) |
| ![](../assets/website-seo-performance-audit.png) **Website SEO & Performance Auditor** | On-page SEO + Core Web Vitals + fix list per page | $5.00 / 1,000 pages | [Open](https://apify.com/evolux-data/website-seo-performance-audit) |
| ![](../assets/dataset-merge-dedup.png) **Advanced Dataset Merge & Deduplication** | Merge several datasets, remove duplicates, keep only new items | $0.25 / 1,000 items | [Open](https://apify.com/evolux-data/dataset-merge-dedup) |
| ![](../assets/website-screenshot-pdf.png) **Website Screenshot & PDF Generator** | Full-page PNG/JPEG/WebP/PDF captures in bulk | $1.00 / 1,000 files | [Open](https://apify.com/evolux-data/website-screenshot-pdf) |

## Quick calls (Python, stdlib)

`examples/apify_client_min.py` works with every tool:

```python
from apify_client_min import run_actor

# Merge two datasets and drop duplicate companies (website ignoring www/https/utm)
unique = run_actor("evolux-data/dataset-merge-dedup",
                   {"datasetIds": ["<DATASET_A>", "<DATASET_B>"], "fields": ["website"],
                    "normalizeUrls": True, "keepStrategy": "most-complete"}, max_charge_usd=0.10)

# Mobile full-page PNG + PDF of two pages
shots = run_actor("evolux-data/website-screenshot-pdf",
                  {"urls": [{"url": "https://example.com"}], "formats": ["png", "pdf"],
                   "device": "mobile", "fullPage": True}, max_charge_usd=0.05)
print(shots[0]["files"]["png"]["url"])
```

## A typical lead pipeline

```
Google Maps scraper  ->  Dataset Merge & Dedup (fields: website, normalizeUrls)
                     ->  Website Contact Extractor (only sites with contacts are billed)
                     ->  Google Sheets / CRM
```
