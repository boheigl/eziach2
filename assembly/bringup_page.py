#!/usr/bin/env python3
"""Writes the bring-up plan (bringup.md) as one HTML page for the claude.ai viewer: its
check boxes tick and stay ticked in the viewer's own browser (localStorage), so the plan
can be followed at the bench on a phone or tablet. Needs python3-markdown (apt).
usage: bringup_page.py bringup.md OUT.html"""
import sys, re, html, datetime, subprocess
import markdown

src, out = sys.argv[1], sys.argv[2]
text = open(src, encoding="utf-8").read()
title_md, body_md = text.split("\n", 1)
title = title_md.lstrip("# ").strip()

body = markdown.markdown(body_md, extensions=["tables", "fenced_code"])
# task list items: "[ ] text" at the start of a list item -> a check box with a stable id
n = 0
def box(m):
    global n
    n += 1
    return f'<li class="task"><input type="checkbox" id="t{n}"><label for="t{n}">'
body = re.sub(r"<li>\[ \] ", box, body)
body = re.sub(r'(<label for="t\d+">)(.*?)</li>', r"\1\2</label></li>", body, flags=re.S)
# sections: each h2 with its content in a <section>, its tasks counted in the heading
parts = re.split(r"(?=<h2>)", body)
secs = []
for p in parts:
    if not p.startswith("<h2>"):
        secs.append(f'<div class="lede">{p}</div>')
        continue
    k = p.count('class="task"')
    head, rest = p.split("</h2>", 1)
    count = f' <span class="count" data-n="{k}"></span>' if k else ""
    secs.append(f'<section>{head}{count}</h2>{rest}</section>')
body = "\n".join(secs)

try:
    rev = subprocess.run(["git", "log", "-1", "--format=%h %cs", "--", src], capture_output=True, text=True).stdout.strip()
except Exception:
    rev = ""

page = f"""<title>Eziach Platinentest</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,600;1,400&family=IBM+Plex+Sans+Condensed:wght@600;700&family=IBM+Plex+Mono:wght@500&display=swap">
<style>
/* a bench sheet: one narrow column, the steps as sections, check boxes large enough for a thumb */
:root {{
  --bg: #f6f7f4; --paper: #ffffff; --fg: #1d2420; --muted: #5d6862; --line: #d9ddd6;
  --accent: #1f6b4f; --accent-soft: #e2efe8; --code: #eef0ec; --done: #9aa59f;
  --head: "IBM Plex Sans Condensed", "Arial Narrow", system-ui, sans-serif;
  --text: "IBM Plex Sans", system-ui, -apple-system, sans-serif;
  --mono: "IBM Plex Mono", ui-monospace, "SFMono-Regular", Menlo, monospace;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #131715; --paper: #1a1f1c; --fg: #e3e8e4; --muted: #9aa59f; --line: #2c342f;
  --accent: #6cc39b; --accent-soft: #1f3329; --code: #232a26; --done: #6b756f; color-scheme: dark }} }}
:root[data-theme="dark"] {{
  --bg: #131715; --paper: #1a1f1c; --fg: #e3e8e4; --muted: #9aa59f; --line: #2c342f;
  --accent: #6cc39b; --accent-soft: #1f3329; --code: #232a26; --done: #6b756f; color-scheme: dark }}
body {{ background: var(--bg); color: var(--fg); font: 16px/1.55 var(--text);
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); padding-block: 0 48px; }}
main {{ max-width: 46rem; margin: 0 auto; display: grid; gap: 14px; }}
header {{ padding-block: 28px 4px; }}
h1 {{ font: 700 2rem/1.15 var(--head); margin: 0; text-wrap: balance; letter-spacing: .01em; }}
.meta {{ color: var(--muted); font-size: .85rem; margin-top: 6px; display: flex; flex-wrap: wrap; gap: 6px 16px; align-items: center; }}
.meta button {{ font: inherit; color: var(--accent); background: none; border: 1px solid var(--line); border-radius: 6px; padding: 2px 10px; cursor: pointer; }}
.meta button:focus-visible, input:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 2px; }}
.lede p {{ margin: 0 0 10px; }}
section {{ background: var(--paper); border: 1px solid var(--line); border-radius: 8px; padding: 4px 18px 10px; min-width: 0; }}
h2 {{ font: 700 1.3rem/1.25 var(--head); margin: 14px 0 8px; display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 12px; text-wrap: balance; }}
.count {{ font: 500 .8rem var(--mono); color: var(--muted); }}
.count.full {{ color: var(--accent); }}
p, li {{ max-width: 65ch; }}
code {{ font: 500 .86em var(--mono); background: var(--code); padding: 1px 5px; border-radius: 4px; overflow-wrap: anywhere; }}
pre {{ background: var(--code); padding: 10px 12px; border-radius: 6px; overflow-x: auto; }}
pre code {{ background: none; padding: 0; overflow-wrap: normal; }}
.tbl {{ overflow-x: auto; }}
table {{ border-collapse: collapse; font-size: .9rem; margin: 6px 0 12px; }}
th, td {{ text-align: left; padding: 6px 10px 6px 0; border-bottom: 1px solid var(--line); vertical-align: top; }}
th {{ font: 600 .75rem var(--text); text-transform: uppercase; letter-spacing: .05em; color: var(--muted); }}
ul {{ padding-left: 1.2em; }}
li.task {{ list-style: none; margin-left: -1.2em; display: grid; grid-template-columns: 28px 1fr; gap: 8px; padding: 5px 0; }}
li.task input {{ width: 22px; height: 22px; margin: 2px 0 0; accent-color: var(--accent); cursor: pointer; }}
li.task label {{ cursor: pointer; min-width: 0; }}
li.task input:checked + label {{ color: var(--done); }}
strong {{ font-weight: 600; }}
@media (prefers-reduced-motion: no-preference) {{ li.task label {{ transition: color .15s; }} }}
</style>
<main>
<header>
  <h1>{html.escape(title)}</h1>
  <div class="meta"><span>Stand {html.escape(rev or datetime.date.today().isoformat())} · <code>assembly/bringup.md</code></span>
  <span id="progress"></span><button type="button" id="reset">Häkchen löschen</button></div>
</header>
{body}
</main>
<script>
(function () {{
  const KEY = "eziach-bringup";
  let state = {{}};
  try {{ state = JSON.parse(localStorage.getItem(KEY) || "{{}}"); }} catch (e) {{ state = {{}}; }}
  const boxes = [...document.querySelectorAll('li.task input')];
  function save() {{ try {{ localStorage.setItem(KEY, JSON.stringify(state)); }} catch (e) {{}} }}
  function update() {{
    const done = boxes.filter(b => b.checked).length;
    document.getElementById("progress").textContent = done + " von " + boxes.length + " erledigt";
    document.querySelectorAll("section").forEach(s => {{
      const c = s.querySelector(".count"); if (!c) return;
      const bs = s.querySelectorAll("li.task input"), d = [...bs].filter(b => b.checked).length;
      c.textContent = d + "/" + bs.length; c.classList.toggle("full", d === bs.length);
    }});
  }}
  boxes.forEach(b => {{ b.checked = !!state[b.id]; b.addEventListener("change", () => {{ state[b.id] = b.checked; save(); update(); }}); }});
  document.getElementById("reset").addEventListener("click", () => {{ state = {{}}; boxes.forEach(b => b.checked = false); save(); update(); }});
  update();
}})();
</script>
"""
page = page.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")
open(out, "w", encoding="utf-8").write(page)
print(f"bringup: {out} ({n} checks)")
