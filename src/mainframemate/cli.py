"""Command line entry point.

Usage:
    python -m mainframemate.cli sample_data/PAYROLL01_joblog.txt
    python -m mainframemate.cli sample_data/PAYROLL01_joblog.txt --json
"""

import argparse
import sys

from mainframemate.parser import parse_job_log_file


def main() -> int:
    ap = argparse.ArgumentParser(description="Summarise a JES2 job log.")
    ap.add_argument("logfile", help="path to a job log text file")
    ap.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = ap.parse_args()

    try:
        job = parse_job_log_file(args.logfile)
    except FileNotFoundError:
        print(f"File not found: {args.logfile}", file=sys.stderr)
        return 1

    if args.json:
        # This JSON is exactly what we'll send to the LLM on Day 2.
        print(job.model_dump_json(indent=2))
        return 0

    print(f"Job {job.job_name} ({job.job_id})  ->  {job.status}")
    print("-" * 50)
    for s in job.steps:
        if s.flushed:
            result = "FLUSHED (skipped)"
        elif s.abend_code:
            result = f"ABEND {s.abend_code}"
        else:
            result = f"RC={s.return_code:02d}"
        marker = "  <-- FAILED HERE" if s is job.first_failure else ""
        print(f"  {s.name:<10} {result:<18} EXCP={s.excp:<6}{marker}")

    if job.failing_module:
        print(f"\nFailing load module : {job.failing_module}")
    if job.reason_code:
        print(f"Reason code         : {job.reason_code}")
    print(f"Message IDs seen    : {', '.join(job.messages)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
