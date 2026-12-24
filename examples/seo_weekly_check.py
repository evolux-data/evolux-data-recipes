"""Weekly SEO + performance check for a list of pages, with a short fix list.

Prints pages whose overall score is below a threshold and their high/medium
issues with the suggested fix. Price: $5.00 per 1,000 pages audited
(10 pages = $0.05); pages that fail to load are free.

    APIFY_TOKEN=... python seo_weekly_check.py https://example.com https://example.com/pricing
    python seo_weekly_check.py --offline
"""
import argparse

from apify_client_min import load_fixture, run_actor

ACTOR = "evolux-data/website-seo-performance-audit"


def report(items, threshold=80):
    lines = []
    for it in items:
        if it.get("error"):
            lines.append(f"[not audited, free] {it['url']}: {it['error']}")
            continue
        s = it.get("scores") or {}
        if s.get("overall", 100) >= threshold:
            continue
        lines.append(f"{it['url']}  overall {s.get('overall')} | seo {s.get('seo')} | perf {s.get('performance')}"
                     f" | LCP {(it.get('metrics') or {}).get('lcpMs')} ms")
        for iss in it.get("issues") or []:
            if iss.get("severity") in ("high", "medium"):
                lines.append(f"   - [{iss['severity']}] {iss['issue']}  Fix: {iss['fix']}")
    return lines


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("urls", nargs="*")
    p.add_argument("--device", choices=["mobile", "desktop"], default="mobile")
    p.add_argument("--threshold", type=int, default=80)
    p.add_argument("--max-charge", type=float, default=0.10)
    p.add_argument("--offline", action="store_true")
    a = p.parse_args(argv)
    if a.offline:
        items = load_fixture("seo_sample.json")
    else:
        if not a.urls:
            p.error("give page URLs, or --offline")
        items = run_actor(ACTOR, {"urls": [{"url": u} for u in a.urls], "device": a.device},
                          max_charge_usd=a.max_charge)
    lines = report(items, a.threshold)
    print("\n".join(lines) if lines else f"All {len(items)} pages score >= {a.threshold}.")
    return lines


if __name__ == "__main__":
    main()
