"""Typed record layouts for a JES2 job log.

Think of these classes as COBOL copybooks: they define the *shape* of a record.
Pydantic adds what copybooks never had: it validates the data when you create
the object and raises a clear error if a field is the wrong type.
"""

from pydantic import BaseModel, Field


class JobStep(BaseModel):
    """One line from the step-timing table (STEPNAME, RC, EXCP, CPU...)."""

    name: str
    return_code: int | None = None     # 0, 4, 8... None when the step abended or was flushed
    abend_code: str | None = None      # e.g. "S0C7", "SB37"
    flushed: bool = False               # step skipped because an earlier step failed
    excp: int = 0                       # I/O count
    cpu_minutes: float = 0.0

    @property
    def failed(self) -> bool:
        return self.abend_code is not None or (self.return_code or 0) >= 8


class JobRun(BaseModel):
    """The whole job: header info plus every step."""

    job_name: str
    job_id: str
    steps: list[JobStep] = Field(default_factory=list)
    failing_module: str | None = None   # load module from the SYMPTOM DUMP, e.g. PAYCALC
    reason_code: str | None = None
    messages: list[str] = Field(default_factory=list)  # IEC/IEF... message IDs seen

    @property
    def status(self) -> str:
        if any(s.abend_code for s in self.steps):
            return "ABEND"
        worst = max((s.return_code or 0 for s in self.steps), default=0)
        return "OK" if worst <= 4 else f"RC={worst}"

    @property
    def max_rc(self) -> int:
        return max((s.return_code for s in self.steps if s.return_code is not None), default=0)

    @property
    def first_failure(self) -> JobStep | None:
        return next((s for s in self.steps if s.failed), None)
