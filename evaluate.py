"""Run beside the existing guarded agent. Does not publish reports."""
import csv, json, os, re, subprocess, sys, time
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent

def main():
    if not (ROOT / 'app.py').is_file():
        raise SystemExit('Copy evaluate.py and cases.json into the folder containing your existing app.py and .env.')
    cases = json.loads((ROOT / 'cases.json').read_text(encoding='utf-8'))
    output = ROOT / 'evaluation_runs' / datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    output.mkdir(parents=True)
    with (output / 'results.csv').open('w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['Actual report / log','Run status','Time (seconds)','Reserved cost (USD)'])
        for case in cases:
            company = case['company']
            print(f"[{case['id']}/{len(cases)}] Researching {company} ...", flush=True)
            start = time.perf_counter()
            try:
                run = subprocess.run([sys.executable, str(ROOT/'app.py'), company], cwd=ROOT,
                    capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=240,
                    env={**os.environ, 'PYTHONIOENCODING':'utf-8'})
                log = run.stdout + '\n' + run.stderr
                status = 'OK' if run.returncode == 0 and 'Private draft saved:' in run.stdout else 'FAILED'
            except subprocess.TimeoutExpired as exc:
                def decode(value):
                    return value.decode('utf-8', 'replace') if isinstance(value, bytes) else (value or '')
                log = decode(exc.stdout) + '\n' + decode(exc.stderr) + '\nTask timed out.'
                status = 'TIMEOUT'
            seconds = round(time.perf_counter()-start, 2)
            match = re.search(r'reserved estimated cost:\s*\$([0-9]+(?:\.[0-9]+)?)', log)
            cost = float(match.group(1)) if match else ''
            # Remove obvious API key patterns before saving logs. Review before publishing.
            log = re.sub(r'(?:gsk_|sk-proj-|sk-)[A-Za-z0-9_-]{15,}', '[REDACTED]', log)
            path = output / f"{case['id']:02d}-{re.sub(r'[^a-z0-9]+','-',company.lower()).strip('-')}.txt"
            path.write_text(log, encoding='utf-8')
            writer.writerow([path.name, status, seconds, cost]); f.flush()
            print(f'  {status} | {seconds:.2f}s | reserved estimate: {cost if cost != "" else "unavailable"}', flush=True)
    print('Results:', output / 'results.csv')
    print('Review reports, then paste CSV rows 2-11 into Evaluation.xlsx at E5. Score each task using the Summary rubric.')
if __name__ == '__main__':
    main()
