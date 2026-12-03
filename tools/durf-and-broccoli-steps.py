"""Copy the tour steps from durf-and-broccoli/script.md into durf-and-broccoli/index.html.

script.md is the source of the tour: per step a region id, title, caption and spoken text, plus
the elevator line and the likely questions. Edit script.md, then run:
    python3 tools/durf-and-broccoli-steps.py
"""
import html, json, re
from pathlib import Path

D = Path(__file__).resolve().parent.parent / "durf-and-broccoli"
src = (D / "script.md").read_text()
TONE = {"durf": "durf", "broccoli": "broc"}
steps = []
for m in re.finditer(r"### Step \d+ · `([\w-]+)`\n\*\*Title:\*\* (.+?)\n\n\*\*Caption:\*\* (.+?)\n\n\*\*Spoken \(\d+ words\):\*\*\n(.+?)\n", src, re.S):
    region = m[1]
    steps.append({"region": region, "tone": TONE.get(region.split("-")[0], "both"),
                  "title": m[2].strip(), "caption": m[3].strip(), "say": m[4].strip()})

def md_inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\[(.+?)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', t)

elevator = re.search(r"\*\*Elevator line.*?\*\*\n(.+?)\n", src, re.S)[1].strip()
qa = re.findall(r"\*\*\d+\. (.+?)\*\*\n(.+?)\n\n", re.search(r"## Likely questions.*?\n\n(.*?)\n---", src, re.S)[1] + "\n\n", re.S)
extra = ('<h3>Elevator line</h3><p>' + md_inline(elevator) + '</p><h3>Likely questions</h3><dl>' +
         "".join(f"<dt>{md_inline(q)}</dt><dd>{md_inline(a)}</dd>" for q, a in qa) + "</dl>")

page = (D / "index.html").read_text()
block = ("/* STEPS:start (generated from script.md by tools/durf-and-broccoli-steps.py; edit script.md) */\n"
         "const STEPS = " + json.dumps(steps, indent=1, ensure_ascii=False) + ";\n"
         "window.DB_EXTRA = " + json.dumps(extra, ensure_ascii=False) + ";\n/* STEPS:end */")
page, n = re.subn(r"/\* STEPS:start.*?/\* STEPS:end \*/", lambda _: block, page, flags=re.S)
assert n == 1
(D / "index.html").write_text(page)
print(len(steps), "steps,", len(qa), "questions")
