# MainframeMate 🖥️🤖

An AI copilot for mainframe operations: it triages failed batch jobs, answers questions over COBOL/JCL documentation, and explains legacy programs.

> Built by a mainframe developer (COBOL/JCL) moving into AI engineering.

## Status
- [x] Day 1: parse JES2 job logs into typed records (Pydantic)
- [ ] Day 2: LLM explains the failure
- [ ] Day 3: structured diagnosis + tool calling
- [ ] Day 4–5: RAG over COBOL/JCL docs
- [ ] Day 6: troubleshooting agent
- [ ] Day 7: FastAPI + Streamlit + Docker
- [ ] Day 8: evals and observability
- [ ] Day 9: deployed live

## Run
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
python -m mainframemate.cli sample_data/PAYROLL01_joblog.txt
pytest
```
