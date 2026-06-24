import json
from pathlib import Path


def load_report():
    path = Path("/app/report.json")
    assert path.exists(), "report.json not found"
    return json.loads(path.read_text())


def test_report_schema():
    """Report contains the required summary fields."""
    report = load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Every non-empty log line is counted."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Distinct client IPs are counted."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """The most-requested path is reported."""
    report = load_report()
    assert report["top_path"] == "/index.html"
