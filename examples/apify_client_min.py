"""Tiny stdlib-only helper to run an Apify Actor and get its dataset items.

The token is read from the APIFY_TOKEN environment variable and sent in the
Authorization header (never in the URL). maxTotalChargeUsd caps what one run
can cost you.
"""
import json
import os
import urllib.parse
import urllib.request

API = "https://api.apify.com/v2/acts/{actor}/run-sync-get-dataset-items"


def run_actor(actor: str, run_input: dict, max_charge_usd: float = 0.50, timeout_s: int = 300) -> list:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_TOKEN first (Apify Console > Settings > API & Integrations).")
    qs = urllib.parse.urlencode({"maxTotalChargeUsd": max_charge_usd})
    req = urllib.request.Request(
        API.format(actor=actor.replace("/", "~")) + "?" + qs,
        data=json.dumps(run_input).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {token}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:
        return json.load(resp)


def load_fixture(name: str) -> list:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "fixtures", name), encoding="utf-8") as f:
        return json.load(f)
