import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Ground truth for the fixed access.log shipped in this task.
EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    try:
        return json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as e:
        raise AssertionError(f"report.json is not valid JSON: {e}")


def test_report_has_required_keys():
    """The report contains all required fields."""
    report = _load_report()
    missing = set(EXPECTED) - set(report)
    assert not missing, f"report.json is missing keys: {missing}"


def test_total_requests_correct():
    report = _load_report()
    assert report["total_requests"] == EXPECTED["total_requests"], (
        f"expected total_requests={EXPECTED['total_requests']}, "
        f"got {report['total_requests']}"
    )


def test_unique_ips_correct():
    report = _load_report()
    assert report["unique_ips"] == EXPECTED["unique_ips"], (
        f"expected unique_ips={EXPECTED['unique_ips']}, got {report['unique_ips']}"
    )


def test_top_path_correct():
    report = _load_report()
    assert report["top_path"] == EXPECTED["top_path"], (
        f"expected top_path={EXPECTED['top_path']!r}, got {report['top_path']!r}"
    )
