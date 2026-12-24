"""Turn PDFs (text or scanned), images and DOCX files into Markdown chunks for RAG.

Writes one JSON line per chunk (source, chunk index, text), ready for any
embedding model or vector database. Price: $1.00 per 1,000 pages, $5.00 per
1,000 pages that need OCR. The 15-page sample below costs about $0.015.

    APIFY_TOKEN=... python ocr_to_rag_chunks.py https://arxiv.org/pdf/1706.03762
    python ocr_to_rag_chunks.py --offline
"""
import argparse
import json
import sys

from apify_client_min import load_fixture, run_actor

ACTOR = "evolux-data/document-to-markdown-ocr"


def to_chunks(items):
    out = []
    for it in items:
        if it.get("error"):
            print(f"skipped {it.get('url')}: {it['error']}", file=sys.stderr)
            continue
        for ch in it.get("chunks") or []:
            out.append({"source": it["url"], "chunk": ch["index"], "ocrPages": it.get("ocrPages", 0),
                        "text": ch["text"]})
    return out


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("urls", nargs="*")
    p.add_argument("--chunk-size", type=int, default=1500)
    p.add_argument("--languages", nargs="*", default=["eng"], help="OCR languages, e.g. eng por spa")
    p.add_argument("--max-charge", type=float, default=0.25)
    p.add_argument("--out", default="chunks.jsonl")
    p.add_argument("--offline", action="store_true")
    a = p.parse_args(argv)

    if a.offline:
        items = load_fixture("ocr_sample.json")
    else:
        if not a.urls:
            p.error("give at least one file URL, or --offline")
        items = run_actor(ACTOR, {"fileUrls": [{"url": u} for u in a.urls], "ocrMode": "auto",
                                  "ocrLanguages": a.languages, "chunkSize": a.chunk_size, "chunkOverlap": 150},
                          max_charge_usd=a.max_charge)
    chunks = to_chunks(items)
    with open(a.out, "w", encoding="utf-8") as f:
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    print(f"{len(items)} files, {len(chunks)} chunks -> {a.out}")
    return chunks


if __name__ == "__main__":
    main()
