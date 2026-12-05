"""Tests = automated checks. Think of them as a job that verifies another job's output.

Run with:  pytest
"""

from pathlib import Path

from mainframemate.parser import parse_job_log_file

DATA = Path(__file__).parent.parent / "sample_data"


def test_payroll_s0c7():
    job = parse_job_log_file(DATA / "PAYROLL01_joblog.txt")
    assert job.job_name == "PAYROLL01"
    assert job.job_id == "JOB04521"
    assert job.status == "ABEND"
    assert [s.name for s in job.steps] == ["SORTIN", "EXTRACT", "CALCPAY", "REPORT"]
    assert job.first_failure.name == "CALCPAY"
    assert job.first_failure.abend_code == "S0C7"
    assert job.failing_module == "PAYCALC"
    assert job.steps[-1].flushed


def test_backup_sb37():
    job = parse_job_log_file(DATA / "BKUPDLY_joblog.txt")
    assert job.job_name == "BKUPDLY"
    assert job.first_failure.name == "COMPRESS"
    assert job.first_failure.abend_code == "SB37"
    assert "IEC030I" in job.messages
