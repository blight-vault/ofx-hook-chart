import json, os, sys
color = "NO_COLOR" not in os.environ and sys.stdout.isatty()
for line in sys.stdin:
    if not line.strip():
        continue
    row = json.loads(line)
    amt = float(row["amount"])
    bar = "#" * max(1, min(30, int(abs(amt) // 25)))
    bar = f"\033[32m{bar}\033[0m" if color and amt >= 0 else bar
    print(f"{row['date']} {amt:8.2f} {bar}")