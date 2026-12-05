"""Parse a raw JES2 job log into a JobRun object.

Mainframe bridge: this is a classic READ -> TRANSFORM -> WRITE batch step.
We read the SYSOUT text line by line, pick out the records we care about,
and build a structured record (JobRun) that later days will hand to an LLM.
"""

import re
from pathlib import Path

from mainframemate.models import JobRun, JobStep

# Regular expressions = pattern matching on text. Each one below is commented.

# "10.02.11 JOB04521 ..."  -> captures the job id
JOB_ID_RE = re.compile(r"\b(JOB\d{5})\b")

# "$HASP373 PAYROLL01 STARTED" -> captures the job name
JOB_NAME_RE = re.compile(r"\$HASP373\s+(\S+)\s+STARTED")

# Step-timing line, e.g. "-PAYROLL01 CALCPAY        *S0C7    1877    .02 ..."
#   group 1 = step name, group 2 = RC / *ABEND / FLUSH, group 3 = EXCP, group 4 = CPU
STEP_RE = re.compile(
    r"^.*?-(?P<job>\S+)\s+(?P<step>\S+)\s+(?P<rc>\*?S[0-9A-F]{3}|\*?U\d{4}|FLUSH|\d{1,4})"
    r"\s+(?P<excp>\d+)\s+(?P<cpu>[\d.]+)"
)

# "SYSTEM COMPLETION CODE=0C7  REASON CODE=00000007"
REASON_RE = re.compile(r"REASON(?: CODE)?=([0-9A-F]{8})")

# "NAME=PAYCALC" inside the symptom dump
MODULE_RE = re.compile(r"^\s*NAME=(\S+)")

# Message IDs like IEF450I, IEC030I, IEA995I
MSG_ID_RE = re.compile(r"\b(I[A-Z]{2}\d{3,4}[A-Z])\b")


def parse_job_log(text: str) -> JobRun:
    job_id = "UNKNOWN"
    job_name = "UNKNOWN"
    steps: list[JobStep] = []
    module = None
    reason = None
    messages: list[str] = []

    for line in text.splitlines():
        if job_id == "UNKNOWN" and (m := JOB_ID_RE.search(line)):
            job_id = m.group(1)

        if m := JOB_NAME_RE.search(line):
            job_name = m.group(1)

        if m := MODULE_RE.search(line):
            module = m.group(1)

        if reason is None and (m := REASON_RE.search(line)):
            reason = m.group(1)

        for msg_id in MSG_ID_RE.findall(line):
            if msg_id not in messages:
                messages.append(msg_id)

        m = STEP_RE.match(line)
        if m and m.group("step") not in ("STEPNAME", "PROCSTEP"):
            rc_field = m.group("rc").lstrip("*")
            step = JobStep(
                name=m.group("step"),
                excp=int(m.group("excp")),
                cpu_minutes=float(m.group("cpu")),
            )
            if rc_field == "FLUSH":
                step.flushed = True
            elif rc_field[0] in "SU" and not rc_field.isdigit():
                step.abend_code = rc_field
            else:
                step.return_code = int(rc_field)
            steps.append(step)

    return JobRun(
        job_name=job_name,
        job_id=job_id,
        steps=steps,
        failing_module=module,
        reason_code=reason,
        messages=messages,
    )


def parse_job_log_file(path: str | Path) -> JobRun:
    return parse_job_log(Path(path).read_text(encoding="utf-8"))
