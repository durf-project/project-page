"""Build one self-contained HTML file of durf-and-broccoli/index.html: the design system CSS and
durf-nav.js inlined and the three pictures as data URIs, so the page also works offline (for
example on a meeting-room laptop) and can be shared as a single file.

Run from the project-page folder, with the durf-design-system and position-paper repositories
cloned next to it:
    python3 tools/durf-and-broccoli-standalone.py [OUT.html] [--fragment]
--fragment leaves out <!doctype>, <html>, <head> and <body> (for hosts that add their own).
"""
import base64, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SIBL = HERE.parent
PAGE = HERE / "durf-and-broccoli" / "index.html"
DS = "https://durf-project.github.io/durf-design-system/"
PP = "https://durf-project.github.io/position-paper/"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = Path(args[0]) if args else HERE / "durf-and-broccoli" / "durf-and-broccoli-standalone.html"
FRAGMENT = "--fragment" in sys.argv

def local(url):
    if url.startswith(DS): return SIBL / "durf-design-system" / url[len(DS):]
    if url.startswith(PP): return SIBL / "position-paper" / url[len(PP):]
    return (PAGE.parent / url).resolve()

def data_uri(url):
    return "data:image/svg+xml;base64," + base64.b64encode(local(url).read_bytes()).decode()

html = PAGE.read_text()
html = re.sub(r'<link rel="stylesheet" href="([^"]+)">', lambda m: "<style>\n" + local(m[1]).read_text() + "\n</style>", html)
html = re.sub(r'<script src="([^"]+)"></script>', lambda m: "<script>\n" + local(m[1]).read_text().replace("</script", "<\\/script") + "\n</script>", html)
html = re.sub(r'<img ([^>]*?)src="([^"]+\.svg)"', lambda m: f'<img {m[1]}src="{data_uri(m[2])}"', html)
html = re.sub(r'<link rel="(icon|canonical)"[^>]*>\n', "", html)
if FRAGMENT:
    attrs = re.search(r"<html([^>]*)>", html)[1]
    sets = "".join(f"document.documentElement.setAttribute('{k}','{v}');" for k, v in re.findall(r'([\w-]+)="([^"]*)"', attrs) if k != "lang")
    html = re.sub(r"<!doctype html>\s*<html[^>]*>\s*<head>\s*", "", html)
    html = re.sub(r'<meta (charset|name="viewport")[^>]*>\n', "", html)
    html = html.replace("</head>\n<body>", "", 1).replace("</body>\n</html>", "")
    html = html.replace("<title>", f"<script>{sets}</script>\n<title>", 1)
OUT.write_text(html)
print("wrote", OUT, len(html) // 1024, "KB")
