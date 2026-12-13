import json
from pathlib import Path

root = Path("data/docs")
files = [p for p in root.rglob("*") if p.is_file()]
print("Total files:", len(files))
for p in files[:5]:
    print(p, p.stat().st_size, "bytes")

print()
print("First file preview:")
print(files[0].read_text(errors="ignore")[:1500])

print()
print("First 3 questions:")
with open("data/questions.jsonl") as f:
    for i, line in enumerate(f):
        if i >= 3:
            break
        print(json.dumps(json.loads(line), indent=2)[:1000])