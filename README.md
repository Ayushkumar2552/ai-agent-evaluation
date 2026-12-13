# Quest 3 — Evaluate your guarded agent

The benchmark uses the original guarded business research agent without changing its prompts or guardrails. Ten questions ask for company products, customers, online presence and three growth proposals. Expected answers are minimum factual anchors, not exhaustive answers. Review the cited evidence and use the binary rubric in the workbook.

## Run
1. Copy `evaluate.py`, `cases.json` and `Evaluation.xlsx` into the inner `guarded-business-research-ai` folder alongside `app.py` and your existing `.env`.
2. Activate your existing virtual environment and run `python evaluate.py`.
3. Open the newly created `evaluation_runs/<timestamp>/results.csv` in Excel. Copy its four data columns (A2:D11) into `Evaluation.xlsx`, sheet Evaluation, cell E5. Do not include the CSV header.
4. Review the corresponding log files. Score every attempted task 1 or 0 using the Summary rubric. Failed/time-out tasks score 0; cost may be missing if no estimate was printed. Do not claim actual billing from reserved estimates.
5. Save the completed workbook. Submit it along with the runner and test set. Logs include research content; review them before sharing, and never upload `.env` or private drafts without approval.

The benchmark executes ten sequential live research tasks. It uses your existing API quota and network. It does not pass `--publish`. A new results folder is made per run; the agent's normal draft files may be overwritten when rerun for the same company/date. The elapsed time is measured with `perf_counter` and includes process startup, search and inference. Costs are parsed from the existing guardrail summary, not inferred for failed runs. The workbook calculates accuracy over scored tasks and reports coverage separately. No measured results are included before live execution.
