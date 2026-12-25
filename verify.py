"""Verify v2 from a clean checkout. Leave reference files untouched."""
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
def run(*args):
    return subprocess.check_output(args, cwd=root)

def compare(name, data):
    expected = (root / name).read_bytes()
    if name.endswith('.json'):
        match = json.loads(data) == json.loads(expected)
    else:
        match = data.replace(b'\r\n', b'\n') == expected.replace(b'\r\n', b'\n')
    if not match:
        raise SystemExit(f'{name} differs from the published reference')
    print(f'PASS  {name}', flush=True)

compare('results.json', run('node', 'model.js'))
compare('rounds.csv', run('node', 'rounds.js'))
compare('check.json', run(sys.executable, '-E', 'check.py', 'rounds.csv'))
print('Verified 80,000 rounds, 240,000 choices and the separate 10,000-run check.')
