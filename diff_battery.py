import difflib, json, sys
prev, curr = [], []
for raw in sys.stdin:
    line = raw.strip()
    if not line or line.startswith("#"): continue
    rec = json.loads(line)
    prev.append(f"{rec['event']} {rec['base_pct']}%\n")
    curr.append(f"{rec['event']} {rec['now_pct']}%\n")
sys.stdout.writelines(difflib.unified_diff(prev, curr, fromfile="base", tofile="now"))