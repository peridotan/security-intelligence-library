#!/usr/bin/env python3
"""Public, versioned SIL summary artifact. No candidate, draft or local environment data."""
import argparse
import json
from pathlib import Path
import re

SCHEMA = "1.0"
ARTICLE = r"(?:cybersecurity|identity-security|ai-security|regulation|risk-management)/[a-z0-9][a-z0-9_-]*/"
MONTH = r"monthly/\d{4}-(?:0[1-9]|1[0-2])/"
QUARTER = r"quarterly/\d{4}-q[1-4]/"
FIELDS = {"path", "title", "meta", "summary"}


def validate(data, site=None):
    if not isinstance(data, dict) or set(data) != {"schema_version", "articles", "monthly", "quarterly"} or data["schema_version"] != SCHEMA:
        raise ValueError("Invalid portal summary schema")
    articles = data["articles"]
    if not isinstance(articles, list) or len(articles) != 6:
        raise ValueError("Expected six public themes")
    rows = [(row, ARTICLE) for row in articles] + [(data["monthly"], MONTH), (data["quarterly"], QUARTER)]
    seen = set()
    for row, pattern in rows:
        if not isinstance(row, dict) or set(row) != FIELDS or any(not isinstance(row[k], str) for k in FIELDS):
            raise ValueError("Invalid summary record")
        path = row["path"]
        if not re.fullmatch(pattern, path) or path in seen or not row["title"].strip() or not row["meta"].strip():
            raise ValueError(f"Invalid or duplicate public path: {path}")
        seen.add(path)
        if site is not None and not (site / path / "index.html").is_file():
            raise ValueError(f"Summary target missing in built site: {path}")
    return data


def write_summary(path, articles, monthly, quarterly):
    data = validate({"schema_version": SCHEMA, "articles": articles, "monthly": monthly, "quarterly": quarterly})
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Public portal summary written: {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", required=True, type=Path)
    args = parser.parse_args()
    summary = args.site / "assets/portal-summary.json"
    validate(json.loads(summary.read_text(encoding="utf-8")), args.site)
    print("Public portal summary schema and all eight built target pages verified")


if __name__ == "__main__":
    main()
