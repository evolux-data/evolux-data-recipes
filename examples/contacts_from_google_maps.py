"""Add business emails and phones to Google Maps leads, then save a clean CSV.

Input: the dataset ID of any Google Maps scraper run in your Apify account
(the website column is detected automatically), or a plain list of websites.
You pay $1.50 per 1,000 websites where at least one email or phone is found;
websites with no contacts are free.

    APIFY_TOKEN=... python contacts_from_google_maps.py --dataset <DATASET_ID>
    APIFY_TOKEN=... python contacts_from_google_maps.py --sites https://example.com https://python.org
    python contacts_from_google_maps.py --offline        # uses fixtures, no account needed
"""
import argparse
import csv
import sys

from apify_client_min import load_fixture, run_actor

ACTOR = "evolux-data/website-contact-extractor"


def best(items, key):
    return items[0][key] if items else ""


def to_rows(items):
    rows = []
    for it in items:
        if not it.get("hasContacts"):
            continue  # not charged and nothing to save
        orig = it.get("original") or {}
        emails = it.get("emails") or []
        phones = it.get("phones") or []
        rows.append({
            "company": orig.get("title") or it.get("companyName") or it.get("domain"),
            "category": orig.get("categoryName", ""),
            "website": it.get("domain"),
            "best_email": best(emails, "email"),
            "email_department": best(emails, "department"),
            "best_phone": best(phones, "phone"),
            "contact_form": it.get("contactFormUrl") or "",
            "quality": it.get("contactQuality"),
            "source_page": (emails[0]["sourcePages"][0] if emails and emails[0].get("sourcePages") else ""),
        })
    return rows


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--dataset", help="Apify dataset ID from a Google Maps scraper run")
    p.add_argument("--sites", nargs="*", help="Websites to check")
    p.add_argument("--max-pages", type=int, default=5, help="Pages read per website (default 5)")
    p.add_argument("--max-charge", type=float, default=0.50, help="Hard cost cap for this run in USD")
    p.add_argument("--out", default="leads_with_contacts.csv")
    p.add_argument("--offline", action="store_true", help="Use fixtures/contacts_sample.json")
    a = p.parse_args(argv)

    if a.offline:
        items = load_fixture("contacts_sample.json")
    else:
        run_input = {"maxPagesPerSite": a.max_pages, "validateEmails": True, "exportFormats": ["csv"]}
        if a.dataset:
            run_input["datasetIds"] = [a.dataset]
        elif a.sites:
            run_input["startUrls"] = [{"url": u} for u in a.sites]
        else:
            p.error("give --dataset, --sites or --offline")
        items = run_actor(ACTOR, run_input, max_charge_usd=a.max_charge)

    rows = to_rows(items)
    if rows:
        with open(a.out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    print(f"{len(items)} websites read, {len(rows)} with contacts -> {a.out if rows else 'nothing saved'}")
    return rows


if __name__ == "__main__":
    sys.exit(0 if main() is not None else 1)
