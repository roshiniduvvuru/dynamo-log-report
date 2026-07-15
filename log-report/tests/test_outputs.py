"""Verifier for dynamo/log-report.

One test per success criterion in instruction.md. Ground truth for the shipped
/app/access.log (6 request lines):
    total_requests = 6
    unique_ips     = 3   (192.168.0.1, 192.168.0.2, 10.0.0.5)
    top_path       = "/index.html"  (3 hits vs 2 for /about.html, 1 for /api/login)
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    """Load the parsed report (used by the value checks below)."""
    return json.loads(REPORT.read_text())


def test_criterion_1_report_is_valid_json():
    """Criterion 1: a file exists at /app/report.json and contains valid JSON."""
    assert REPORT.exists(), "no file at /app/report.json"
    json.loads(REPORT.read_text())  # raises JSONDecodeError if not valid JSON


def test_criterion_2_object_with_required_keys():
    """Criterion 2: the JSON is an object with keys total_requests, unique_ips, top_path."""
    data = _load()
    assert isinstance(data, dict), "report.json must be a JSON object"
    assert {"total_requests", "unique_ips", "top_path"} <= set(data), "missing required keys"


def test_criterion_3_total_requests():
    """Criterion 3: total_requests equals the number of request lines in access.log."""
    assert _load()["total_requests"] == 6


def test_criterion_4_unique_ips():
    """Criterion 4: unique_ips equals the number of distinct client IP addresses."""
    assert _load()["unique_ips"] == 3


def test_criterion_5_top_path():
    """Criterion 5: top_path equals the most-requested path in the log."""
    assert _load()["top_path"] == "/index.html"
