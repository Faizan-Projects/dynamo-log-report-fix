import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains a single valid JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    data = load_report()
    assert isinstance(data, dict), "report.json must contain a single JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of request entries in the log."""
    data = load_report()
    assert data["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP addresses."""
    data = load_report()
    assert data["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path."""
    data = load_report()
    assert data["top_path"] == "/index.html"
