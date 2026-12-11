#!/usr/bin/env python3
"""Generate the browser-readable textbook (avoids GitHub PDF viewer issues)."""

import importlib.util
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "GitHub_on_iPhone_16_Textbook.pdf"
OUT = ROOT / "web"


def load_weeks():
    spec = importlib.util.spec_from_file_location("build_pdf", ROOT / "textbook" / "build_pdf.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.WEEKS


def esc(t: str) -> str:
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build() -> None:
    weeks = load_weeks()
    OUT.mkdir(exist_ok=True)
    (OUT / "pdf").mkdir(exist_ok=True)
    if not PDF.exists():
        raise SystemExit("PDF missing — run textbook/build_pdf.py first")
    shutil.copy(PDF, OUT / "pdf" / PDF.name)

    week_nav = "\n".join(
        f'<a class="week-link" href="#week-{w["num"]}">{w["num"]:02d}. {esc(w["title"])}</a>'
        for w in weeks
    )

    sections = []
    for w in weeks:
        lessons = "".join(f"<h3>{esc(t)}</h3><p>{esc(b)}</p>" for t, b in w["lessons"])
        goals = "".join(f"<li>{esc(g)}</li>" for g in w["goals"])
        exercises = "".join(f"<li>{esc(e)}</li>" for e in w["exercises"])
        checks = "".join(f"<li>{esc(c)}</li>" for c in w["checklist"])
        sections.append(
            f"""
<section class="week" id="week-{w["num"]}">
  <p class="eyebrow">Week {w["num"]}</p>
  <h2>{esc(w["title"])}</h2>
  <p class="focus">{esc(w["focus"])}</p>
  <h3>Learning goals</h3>
  <ul>{goals}</ul>
  <h3>Lessons</h3>
  {lessons}
  <h3>Exercises</h3>
  <ol>{exercises}</ol>
  <h3>Exit checklist</h3>
  <ul class="checklist">{checks}</ul>
</section>"""
        )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>GitHub on iPhone 16 — 16-Week Textbook</title>
<style>
  :root {{
    --ink: #1a1f2e;
    --muted: #57606a;
    --accent: #238636;
    --bg: #f7f4ef;
    --card: #ffffff;
    --rule: #d8d2c8;
  }}
  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{
    margin: 0;
    font-family: "Iowan Old Style", "Palatino Linotype", Palatino, "Book Antiqua", Georgia, serif;
    color: var(--ink);
    background:
      radial-gradient(1200px 600px at 10% -10%, #e7efe8 0%, transparent 55%),
      radial-gradient(900px 500px at 100% 0%, #efe6d8 0%, transparent 50%),
      var(--bg);
    line-height: 1.55;
  }}
  .hero {{
    background: linear-gradient(160deg, #0d1117 0%, #161b22 55%, #1f3d2a 100%);
    color: #f0f3f6;
    padding: 4.5rem 1.25rem 3.5rem;
  }}
  .hero-inner {{ max-width: 720px; margin: 0 auto; }}
  .brand {{
    font-family: ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif;
    font-size: 0.8rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #3fb950;
    margin: 0 0 1rem;
  }}
  h1 {{
    font-size: clamp(2.2rem, 6vw, 3.4rem);
    line-height: 1.08;
    margin: 0 0 0.85rem;
    font-weight: 700;
  }}
  .hero p {{
    font-size: 1.05rem;
    color: #c9d1d9;
    max-width: 34rem;
    margin: 0 0 1.5rem;
  }}
  .cta-row {{ display: flex; flex-wrap: wrap; gap: 0.75rem; }}
  .btn {{
    font-family: ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif;
    display: inline-block;
    text-decoration: none;
    border-radius: 8px;
    padding: 0.7rem 1rem;
    font-size: 0.95rem;
    font-weight: 600;
  }}
  .btn-primary {{ background: #238636; color: white; }}
  .btn-ghost {{ background: transparent; color: #f0f3f6; border: 1px solid #30363d; }}
  main {{ max-width: 720px; margin: 0 auto; padding: 2rem 1.25rem 4rem; }}
  .toc {{
    background: var(--card);
    border: 1px solid var(--rule);
    border-radius: 12px;
    padding: 1.25rem 1.25rem 0.75rem;
    margin-bottom: 2rem;
  }}
  .toc h2 {{ margin-top: 0; font-size: 1.2rem; }}
  .week-link {{
    display: block;
    text-decoration: none;
    color: var(--ink);
    font-family: ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif;
    font-size: 0.92rem;
    padding: 0.35rem 0;
    border-bottom: 1px solid #eee;
  }}
  .week-link:last-child {{ border-bottom: 0; }}
  .week {{
    padding: 1.5rem 0 2rem;
    border-bottom: 1px solid var(--rule);
  }}
  .eyebrow {{
    font-family: ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif;
    color: var(--accent);
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    font-size: 0.75rem;
    margin: 0 0 0.4rem;
  }}
  h2 {{ font-size: 1.7rem; margin: 0 0 0.5rem; line-height: 1.2; }}
  h3 {{
    font-family: ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif;
    font-size: 1rem;
    margin: 1.25rem 0 0.45rem;
  }}
  .focus {{ color: var(--muted); font-style: italic; margin-top: 0; }}
  ul, ol {{ padding-left: 1.2rem; }}
  li {{ margin: 0.35rem 0; }}
  .checklist li::marker {{ content: "☐ "; }}
  footer {{
    max-width: 720px;
    margin: 0 auto 3rem;
    padding: 0 1.25rem;
    color: var(--muted);
    font-size: 0.9rem;
  }}
</style>
</head>
<body>
  <header class="hero">
    <div class="hero-inner">
      <p class="brand">GitHub on iPhone 16</p>
      <h1>16-week textbook</h1>
      <p>A practical course for reviewing, triaging, and contributing from your phone — without fighting GitHub’s PDF viewer.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="#contents">Start reading</a>
        <a class="btn btn-ghost" href="./pdf/GitHub_on_iPhone_16_Textbook.pdf" download>Download PDF</a>
      </div>
    </div>
  </header>
  <main>
    <section class="toc" id="contents">
      <h2>Contents</h2>
      {week_nav}
    </section>
    {''.join(sections)}
  </main>
  <footer>
    Open this page in Safari on your iPhone. Use Download PDF if you want the printable file.
  </footer>
</body>
</html>
"""
    (OUT / "index.html").write_text(html)
    print(f"Wrote {OUT / 'index.html'}")


if __name__ == "__main__":
    build()
