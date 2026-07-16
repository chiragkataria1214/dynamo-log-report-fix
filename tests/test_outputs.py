"""Verifier for dynamo/log-report.

Grades the real outcome of /app/report.json against the answer computed from the
shipped /app/access.log. One test per numbered success criterion in instruction.md.
Expected answer for the shipped log (6 requests from 3 distinct IPs):
    total_requests = 6
    unique_ips     = 3
    top_path       = "/index.html"   (/index.html x3 > /about.html x2 > /api/login x1)
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    """Load /app/report.json as JSON (fails clearly if missing or malformed)."""
    assert REPORT.exists(), "no /app/report.json found"
    return json.loads(REPORT.read_text())


def test_report_schema():
    """Criterion 1: report.json is a JSON object with EXACTLY the three required
    keys and correct types (integer, integer, string)."""
    data = _load()
    assert isinstance(data, dict), "report.json must be a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"keys must be exactly total_requests, unique_ips, top_path; got {sorted(data)}"
    )
    assert isinstance(data["total_requests"], int) and not isinstance(
        data["total_requests"], bool
    ), "total_requests must be an integer"
    assert isinstance(data["unique_ips"], int) and not isinstance(
        data["unique_ips"], bool
    ), "unique_ips must be an integer"
    assert isinstance(data["top_path"], str), "top_path must be a string"


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty log lines (6)."""
    assert _load()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    assert _load()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the most-requested path (/index.html)."""
    assert _load()["top_path"] == "/index.html"
