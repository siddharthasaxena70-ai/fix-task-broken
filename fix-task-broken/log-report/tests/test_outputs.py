import json
from pathlib import Path


def test_report_exists():
    """Verifies the instruction criterion that /app/report.json exists."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """Verifies the instruction criterion that /app/report.json is non-empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_report_matches_expected_summary():
    """Verifies the instruction criterion that /app/report.json contains the expected summary values."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report == {
        "total_requests": 6,
        "unique_ips": 3,
        "top_path": "/index.html",
    }, "report.json does not match the expected summary"
