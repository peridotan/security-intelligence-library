import json
from pathlib import Path
import tempfile
import unittest
from portal_summary import validate, write_summary


def record(path):
    return dict(path=path, title="公開テーマ", meta="November 2026", summary="概要")


def fixture():
    return dict(schema_version="1.0",
                articles=[record(f"ai-security/theme-{i}/") for i in range(6)],
                monthly=record("monthly/2026-11/"),
                quarterly=record("quarterly/2026-q3/"))


class SummaryTests(unittest.TestCase):
    def test_deterministic_export_and_targets(self):
        data = fixture()
        with tempfile.TemporaryDirectory() as d:
            site = Path(d)
            output = site / "assets/portal-summary.json"
            for row in data["articles"] + [data["monthly"], data["quarterly"]]:
                target = site / row["path"] / "index.html"
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("public", encoding="utf-8")
            write_summary(output, data["articles"], data["monthly"], data["quarterly"])
            first = output.read_bytes()
            self.assertEqual(validate(json.loads(first), site), data)
            write_summary(output, data["articles"], data["monthly"], data["quarterly"])
            self.assertEqual(output.read_bytes(), first)
            (site / data["monthly"]["path"] / "index.html").unlink()
            with self.assertRaises(ValueError):
                validate(data, site)

    def test_reject_non_public_paths(self):
        for path in ("../draft/", ".automation-review/secret/", "https://example.org/", "ai-security/../draft/", "ai-security/theme/?q=1"):
            data = fixture()
            data["articles"][0]["path"] = path
            with self.subTest(path=path), self.assertRaises(ValueError):
                validate(data)

    def test_reject_duplicate_or_wrong_count(self):
        data = fixture()
        data["articles"][1] = data["articles"][0]
        with self.assertRaises(ValueError):
            validate(data)
        data = fixture()
        data["articles"].pop()
        with self.assertRaises(ValueError):
            validate(data)

    def test_reject_invalid_schema_or_internal_fields(self):
        data = fixture()
        data["schema_version"] = "2.0"
        with self.assertRaises(ValueError):
            validate(data)
        data = fixture()
        data["articles"][0]["draft"] = "private"
        with self.assertRaises(ValueError):
            validate(data)

    def test_reject_invalid_review_path(self):
        data = fixture()
        data["monthly"]["path"] = "monthly/2026-13/"
        with self.assertRaises(ValueError):
            validate(data)
        data = fixture()
        data["quarterly"]["path"] = "quarterly/2026-q5/"
        with self.assertRaises(ValueError):
            validate(data)
