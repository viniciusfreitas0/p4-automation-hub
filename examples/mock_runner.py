"""Safe, local-only mock for the portfolio automation workflow.

This example does not connect to ERP, Outlook, browsers, network shares, or email.
It reads synthetic rows and writes a local JSON execution log only.
"""
from __future__ import annotations
import argparse
import csv
import json
import logging
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

CASE_ROOT = Path(__file__).resolve().parents[1]
INPUT = CASE_ROOT / "samples" / "automation_input_synthetic.csv"
OUTPUT = CASE_ROOT / "examples" / "mock_execution_log.json"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
LOGGER = logging.getLogger("portfolio.mock_runner")

@dataclass(frozen=True)
class TaskResult:
    synthetic_report_key: str
    result: str
    detail: str
    executed_at_utc: str

class MockAdapter:
    """Stand-in only; it never invokes a real desktop application."""
    def create_preview(self, synthetic_report_key: str) -> str:
        return f"MOCK_PREVIEW_CREATED:{synthetic_report_key}"

class Runner:
    def __init__(self, adapter: MockAdapter) -> None:
        self.adapter = adapter
        self.seen_keys: set[str] = set()

    def process(self, row: dict[str, str]) -> TaskResult:
        key = row["SyntheticReportKey"].strip()
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        if not key:
            return TaskResult("", "REVIEW", "Missing synthetic key", now)
        if key in self.seen_keys:
            return TaskResult(key, "SKIPPED_DUPLICATE", "Duplicate in this mock batch", now)
        self.seen_keys.add(key)
        detail = self.adapter.create_preview(key)
        return TaskResult(key, "MOCK_ONLY", detail, now)

def read_input(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))

def main() -> None:
    parser = argparse.ArgumentParser(description="Run a local synthetic mock; no live integrations exist.")
    parser.add_argument("--input", type=Path, default=INPUT, help="Local synthetic CSV sample")
    parser.add_argument("--output", type=Path, default=OUTPUT, help="Local mock JSON log")
    args = parser.parse_args()
    runner = Runner(MockAdapter())
    results = [asdict(runner.process(row)) for row in read_input(args.input)]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"mode": "MOCK_ONLY", "results": results}, indent=2) + "\n", encoding="utf-8")
    LOGGER.info("Wrote %d synthetic mock results to %s", len(results), args.output)

if __name__ == "__main__":
    main()
