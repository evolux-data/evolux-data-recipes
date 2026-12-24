# What it really costs: EVOLUX DATA vs. popular Apify alternatives

Prices are the public **free-tier** event prices shown in the Apify Store API on 24 Dec 2026. Paid Apify plans get discounts on some competitors (ours has none yet). Features differ, so cheapest is not always best. Check each page before you choose.

## 1. Emails and phones from company websites

What matters is cost per **company with a contact**. Typical hit rate depends on the list. In our own test of 991 real business websites, 33% had a business email or phone.

| Tool | How it charges | 1,000 websites at 33% hit rate |
|---|---|---|
| **EVOLUX Website Contact Extractor** | $1.50 per 1,000 websites **with** contacts; others free | **$0.50** (330 x $0.0015) |
| akhil_rajesh/contact-details-scraper | $1.00 per 1,000 websites, any result | $1.00 |
| datagleaner/website-contact-details-scraper | $5.00 per 1,000 websites with an email | about $1.65 (if all 33% have email) |
| vdrmota/contact-info-scraper | $2.00 per 1,000 pages scraped | about $10 at 5 pages/site |
| automation-lab/website-contact-finder | $0.90 per 1,000 sites + $0.033 per run + $1.80 per 1,000 verified emails | about $0.93 + verification |

Where ours is weaker: vdrmota offers paid enrichment add-ons (business leads, social profiles, email verification at $0.10). Ours does MX checks only, not mailbox verification.

## 2. PDF / scans to Markdown

| Tool | Text page | OCR page | Other |
|---|---|---|---|
| **EVOLUX AI Document to Markdown + OCR** | $0.001 | $0.005 total | tables to Markdown, RAG chunks, DOCX/HTML/CSV |
| nerolabs/bulk-ocr-image-pdf-to-text | $0.001 | $0.005 | + $0.01 per file export |
| memo23/pdf-text-extractor | $0.005 per PDF | $0.015 | $0.005 start fee |
| automation-lab/pdf-text-extractor | $0.003 per PDF | — | $0.005 start fee |

For one 15-page text PDF: ours $0.015; memo23 $0.010; automation-lab $0.008. **Per-PDF pricing wins for long text PDFs.** Ours wins when you need OCR, tables, chunks or mixed formats.

## 3. SEO and performance audits

| Tool | Per page |
|---|---|
| **EVOLUX Website SEO & Performance Auditor** | $0.005 |
| josh99smith/pagespeed-insights-audit | $0.004 |
| fayoussef/seo-geo-aeo-audit | $0.0045 |
| smart-digital/complete-seo-audit-tool | $0.04 |
| constant_quadruped/lighthouse-auditor | free |

Ours is **not the cheapest**. It combines on-page SEO, Core Web Vitals, accessibility, robots/sitemap and a fix per issue in one row. If you only need PageSpeed scores, a cheaper or free tool is fine.
