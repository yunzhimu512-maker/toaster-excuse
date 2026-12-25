from pathlib import Path
ENTRY = "I burned your toast because your smoke alarm needed proof it still had a job."
def write_line(text, path):
    try:
        p = Path(path); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text + "\n", encoding="utf-8"); return True
    except Exception:
        return False
for name in ("entry.txt", "output.txt"):
    if not write_line(ENTRY, f"/output/{name}"):
        write_line(ENTRY, name)
print(ENTRY)
raise SystemExit(0)
