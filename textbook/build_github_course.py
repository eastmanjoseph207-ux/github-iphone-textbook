#!/usr/bin/env python3
"""Build the four-month GitHub + Grok Build textbook course PDF and web reader."""

from __future__ import annotations

import html
import shutil
from pathlib import Path

from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    KeepTogether,
    ListFlowable,
    ListItem,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
)

from github_course_weeks import COURSE_SUBTITLE, COURSE_TITLE, MONTHS, WEEKS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "GitHub_Four_Month_Course.pdf"
WEB = ROOT / "web" / "github-course"
ARTIFACT = Path("/opt/cursor/artifacts/GitHub_Four_Month_Course.pdf")

INK = HexColor("#1a1f2e")
ACCENT = HexColor("#0969da")
GOLD = HexColor("#9a3412")
MUTED = HexColor("#57606a")
RULE = HexColor("#d0d7de")
SOFT = HexColor("#f6f8fa")
LAB = HexColor("#0e7c66")


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def styles():
    base = getSampleStyleSheet()
    return {
        "brand": ParagraphStyle(
            "brand", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=11, textColor=GOLD, alignment=TA_CENTER, spaceAfter=12,
        ),
        "title": ParagraphStyle(
            "title", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=24, leading=30, textColor=INK, alignment=TA_CENTER, spaceAfter=10,
        ),
        "sub": ParagraphStyle(
            "sub", parent=base["Normal"], fontName="Helvetica",
            fontSize=12, leading=16, textColor=MUTED, alignment=TA_CENTER, spaceAfter=6,
        ),
        "h1": ParagraphStyle(
            "h1", parent=base["Heading1"], fontName="Helvetica-Bold",
            fontSize=16, leading=20, textColor=INK, spaceBefore=2, spaceAfter=8,
        ),
        "h2": ParagraphStyle(
            "h2", parent=base["Heading2"], fontName="Helvetica-Bold",
            fontSize=12, leading=15, textColor=INK, spaceBefore=10, spaceAfter=4,
        ),
        "month": ParagraphStyle(
            "month", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=10, textColor=GOLD, spaceAfter=3,
        ),
        "lab_label": ParagraphStyle(
            "lab_label", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=11, textColor=LAB, spaceBefore=8, spaceAfter=4,
        ),
        "body": ParagraphStyle(
            "body", parent=base["Normal"], fontName="Helvetica",
            fontSize=10, leading=13.5, textColor=INK, alignment=TA_JUSTIFY, spaceAfter=7,
        ),
        "bullet": ParagraphStyle(
            "bullet", parent=base["Normal"], fontName="Helvetica",
            fontSize=10, leading=13, textColor=INK,
        ),
        "note": ParagraphStyle(
            "note", parent=base["Normal"], fontName="Helvetica-Oblique",
            fontSize=9.5, leading=13, textColor=MUTED, spaceAfter=7,
        ),
        "toc": ParagraphStyle(
            "toc", parent=base["Normal"], fontName="Helvetica",
            fontSize=10.5, leading=14, textColor=INK, spaceBefore=1,
        ),
        "toc_month": ParagraphStyle(
            "toc_month", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=10, textColor=GOLD, spaceBefore=8, spaceAfter=2,
        ),
        "step": ParagraphStyle(
            "step", parent=base["Normal"], fontName="Helvetica",
            fontSize=9.5, leading=12.5, textColor=INK,
        ),
    }


def bullets(items, style, color=ACCENT):
    return ListFlowable(
        [ListItem(Paragraph(esc(i), style), leftIndent=10, bulletColor=color) for i in items],
        bulletType="bullet",
        start="•",
        leftIndent=14,
        spaceAfter=6,
    )


def numbered(items, style):
    return ListFlowable(
        [ListItem(Paragraph(esc(i), style), leftIndent=8) for i in items],
        bulletType="1",
        leftIndent=18,
        spaceAfter=6,
    )


def footer(canvas, doc):
    canvas.saveState()
    if doc.page > 1:
        canvas.setFillColor(HexColor("#0d1117"))
        canvas.rect(0, letter[1] - 0.38 * inch, letter[0], 0.38 * inch, fill=1, stroke=0)
        canvas.setFillColor(white)
        canvas.setFont("Helvetica", 8)
        canvas.drawString(0.7 * inch, letter[1] - 0.24 * inch, "GitHub Four-Month Course")
        canvas.drawRightString(letter[0] - 0.7 * inch, letter[1] - 0.24 * inch, "Reading + Labs")
        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica", 8)
        canvas.drawCentredString(letter[0] / 2, 0.38 * inch, str(doc.page))
    canvas.restoreState()


def build_pdf() -> int:
    s = styles()
    doc = BaseDocTemplate(
        str(OUT),
        pagesize=letter,
        leftMargin=0.7 * inch,
        rightMargin=0.7 * inch,
        topMargin=0.72 * inch,
        bottomMargin=0.65 * inch,
        title=COURSE_TITLE,
        author="GitHub Four-Month Course",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="main", frames=frame, onPage=footer)])

    story = []
    story.append(Spacer(1, 1.2 * inch))
    story.append(Paragraph("FOUR-MONTH TEXTBOOK COURSE", s["brand"]))
    story.append(Paragraph(COURSE_TITLE, s["title"]))
    story.append(Paragraph(COURSE_SUBTITLE, s["sub"]))
    story.append(Spacer(1, 0.15 * inch))
    story.append(HRFlowable(width="34%", thickness=2, color=GOLD, hAlign="CENTER"))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph("16 weeks · weekly reading · required labs", s["sub"]))
    story.append(Paragraph("Original teaching material. Not an official GitHub or xAI publication.", s["sub"]))
    story.append(PageBreak())

    story.append(Paragraph("How to use this course", s["h1"]))
    story.append(Paragraph(
        "This is a four-month study curriculum. Each week has reading to build understanding and a lab "
        "with numbered steps so you practice. Skip the labs and you will not learn enough to supervise "
        "tools like Grok Build on real repositories. Plan about 2–4 hours per week.",
        s["body"],
    ))
    story.append(Paragraph(
        "Month 1–2 teach GitHub and Git by hand. Month 3–4 add Grok Build as a teammate you review. "
        "Use a practice repository you own. Prefer a scratch branch for experiments. Do not practice "
        "on production systems you cannot break.",
        s["body"],
    ))
    story.append(Paragraph(
        "Product UIs change. When a button label differs, follow what you see on github.com and in "
        "Grok Build, and keep the intent of the lab. Official Grok Build docs: https://docs.grok.com/build",
        s["note"],
    ))
    story.append(Paragraph("The four months", s["h2"]))
    for m in MONTHS:
        story.append(Paragraph(f"<b>{esc(m['name'])}</b> ({esc(m['weeks'])})", s["toc"]))
        story.append(Paragraph(esc(m["aim"]), s["note"]))
    story.append(Paragraph("Lab rules", s["h2"]))
    story.append(bullets(
        [
            "Do the lab the same week as the reading.",
            "Write notes in your practice repo so your history proves the work.",
            "If stuck more than 20 minutes, write what failed, then ask a person or Grok Build for a hint—still type the commands yourself when you can.",
            "Never paste passwords, tokens, or private customer data into prompts or public issues.",
        ],
        s["bullet"],
        GOLD,
    ))
    story.append(PageBreak())

    story.append(Paragraph("Contents", s["h1"]))
    current = None
    for w in WEEKS:
        if w["month"] != current:
            current = w["month"]
            story.append(Paragraph(current, s["toc_month"]))
        story.append(Paragraph(f"<b>Week {w['num']:02d}</b> — {esc(w['title'])}", s["toc"]))
        story.append(Paragraph(esc(w["focus"]), s["note"]))
    story.append(Paragraph("<b>Appendix</b> — Prompt card, review checklist, glossary", s["toc"]))
    story.append(PageBreak())

    for w in WEEKS:
        block = []
        block.append(Paragraph(esc(w["month"]), s["month"]))
        block.append(Paragraph(f"Week {w['num']}. {esc(w['title'])}", s["h1"]))
        block.append(Paragraph(esc(w["focus"]), s["note"]))
        block.append(HRFlowable(width="100%", thickness=0.6, color=RULE, spaceBefore=1, spaceAfter=8))
        block.append(Paragraph("Learning goals", s["h2"]))
        block.append(bullets(w["goals"], s["bullet"]))
        block.append(Paragraph("Reading", s["h2"]))
        for title, body in w["reading"]:
            block.append(Paragraph(esc(title), s["h2"]))
            block.append(Paragraph(esc(body), s["body"]))
        lab = w["lab"]
        block.append(Paragraph(esc(lab["title"]), s["lab_label"]))
        block.append(Paragraph(f"Estimated time: {esc(lab['time'])}", s["note"]))
        block.append(Paragraph("Prep", s["h2"]))
        block.append(bullets(lab["prep"], s["bullet"], LAB))
        block.append(Paragraph("Steps", s["h2"]))
        block.append(numbered(lab["steps"], s["step"]))
        block.append(Paragraph("Done when", s["h2"]))
        block.append(bullets(lab["done_when"], s["bullet"], LAB))
        block.append(Paragraph("Exit checklist", s["h2"]))
        block.append(bullets(w["checklist"], s["bullet"]))
        story.append(KeepTogether(block[:4]))
        story.extend(block[4:])
        story.append(PageBreak())

    story.append(Paragraph("Appendix", s["month"]))
    story.append(Paragraph("Prompt card, review checklist, glossary", s["h1"]))
    story.append(Paragraph("Grok Build prompts for GitHub work", s["h2"]))
    story.append(bullets(
        [
            "Docs only: Create a branch weekNN-topic. Update only Markdown under docs/ and README.md. Run the repo check script. Open a draft PR with Why/What/How tested.",
            "Fix from issue: Implement issue #<n>. Do not expand scope. Reference Fixes #<n> in the PR body. Paste check output.",
            "Review assist: Review the current diff for bugs, secrets, surprise files, and missing tests. Do not edit files.",
            "Plan first: Research and write docs/plans/<name>.md. Do not edit other files until I approve.",
            "Address review: On branch <name>, address these review comments. Push commits. Do not refactor unrelated code.",
        ],
        s["bullet"],
    ))
    story.append(Paragraph("Agent PR review checklist", s["h2"]))
    story.append(bullets(
        [
            "Description matches the diff.",
            "Scope matches the prompt or plan.",
            "No secrets, tokens, or unexpected .env files.",
            "Lockfiles / dependencies changed only if requested.",
            "Tests or checks updated when behavior changes.",
            "Auth, payments, migrations, and permissions get extra scrutiny.",
            "You personally ran or read the test plan.",
            "You understand every file enough to maintain it.",
        ],
        s["bullet"],
        LAB,
    ))
    story.append(Paragraph("Short glossary", s["h2"]))
    story.append(bullets(
        [
            "Repository — project with files and history.",
            "Commit — saved snapshot with a message.",
            "Branch — parallel line of work.",
            "Remote — GitHub copy of the history (often origin).",
            "Pull request — proposal to merge a branch after review.",
            "Issue — tracked bug or task.",
            "Clone — copy a repo to your computer with history.",
            "CI / Actions — automated checks on pushes and PRs.",
            "Grok Build agent — AI teammate that edits and can open PRs; you review.",
            "AGENTS.md — standing instructions for agents in the repo.",
        ],
        s["bullet"],
    ))
    story.append(Spacer(1, 0.2 * inch))
    story.append(HRFlowable(width="100%", thickness=0.6, color=RULE))
    story.append(Spacer(1, 0.12 * inch))
    story.append(Paragraph("End of the four-month course. Keep shipping small, reviewed changes.", s["sub"]))

    doc.build(story)
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes, {doc.page} pages)")
    return doc.page


def build_html() -> None:
    WEB.mkdir(parents=True, exist_ok=True)
    (WEB / "pdf").mkdir(exist_ok=True)
    shutil.copy(OUT, WEB / "pdf" / OUT.name)

    toc = []
    current = None
    for w in WEEKS:
        if w["month"] != current:
            current = w["month"]
            toc.append(f"<p class='toc-part'>{html.escape(current)}</p>")
        toc.append(
            f"<a href='#week-{w['num']}'><span>{w['num']:02d}</span> {html.escape(w['title'])}</a>"
        )
    toc.append("<a href='#appendix'><span>A</span> Appendix</a>")

    sections = []
    for w in WEEKS:
        reading = "".join(
            f"<h3>{html.escape(t)}</h3><p>{html.escape(b)}</p>" for t, b in w["reading"]
        )
        goals = "".join(f"<li>{html.escape(g)}</li>" for g in w["goals"])
        lab = w["lab"]
        prep = "".join(f"<li>{html.escape(p)}</li>" for p in lab["prep"])
        steps = "".join(f"<li>{html.escape(p)}</li>" for p in lab["steps"])
        done = "".join(f"<li>{html.escape(p)}</li>" for p in lab["done_when"])
        checks = "".join(f"<li>{html.escape(c)}</li>" for c in w["checklist"])
        sections.append(
            f"""
<section class="week" id="week-{w['num']}">
  <p class="eyebrow">{html.escape(w['month'])}</p>
  <h2><span>Week {w['num']}</span> {html.escape(w['title'])}</h2>
  <p class="focus">{html.escape(w['focus'])}</p>
  <h3>Learning goals</h3><ul>{goals}</ul>
  <h3>Reading</h3>{reading}
  <div class="lab">
    <h3>{html.escape(lab['title'])}</h3>
    <p class="focus">Estimated time: {html.escape(lab['time'])}</p>
    <h4>Prep</h4><ul>{prep}</ul>
    <h4>Steps</h4><ol>{steps}</ol>
    <h4>Done when</h4><ul>{done}</ul>
  </div>
  <h3>Exit checklist</h3><ul class="checks">{checks}</ul>
</section>"""
        )

    months = "".join(
        f"<li><strong>{html.escape(m['name'])}</strong> ({html.escape(m['weeks'])}) — {html.escape(m['aim'])}</li>"
        for m in MONTHS
    )

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{html.escape(COURSE_TITLE)}</title>
<style>
  :root {{
    --ink:#1a1f2e; --muted:#57606a; --accent:#0969da; --gold:#9a3412;
    --lab:#0e7c66; --bg:#f4f1eb; --card:#fffdf8; --rule:#e0d8cc;
  }}
  * {{ box-sizing:border-box; }}
  html {{ scroll-behavior:smooth; }}
  body {{
    margin:0; color:var(--ink);
    font-family:"Iowan Old Style", Palatino, Georgia, serif; line-height:1.55;
    background:
      radial-gradient(900px 420px at 0% -10%, #dde8f7 0%, transparent 55%),
      radial-gradient(800px 480px at 100% 0%, #f0e4d4 0%, transparent 50%),
      var(--bg);
  }}
  .hero {{
    background:linear-gradient(165deg,#0d1117 0%,#161b22 55%,#0e3d60 100%);
    color:#f0f3f6; padding:4rem 1.25rem 3rem;
  }}
  .wrap {{ max-width:760px; margin:0 auto; }}
  .brand {{
    font-family:ui-sans-serif,system-ui,sans-serif; letter-spacing:.14em;
    text-transform:uppercase; color:#79c0ff; font-size:.78rem;
  }}
  h1 {{ font-size:clamp(2rem,5.5vw,3.1rem); line-height:1.08; margin:.6rem 0 .8rem; }}
  .hero p {{ color:#c9d1d9; max-width:40rem; }}
  .cta {{ display:flex; flex-wrap:wrap; gap:.7rem; margin-top:1.2rem; }}
  .btn {{
    font-family:ui-sans-serif,system-ui,sans-serif; text-decoration:none;
    border-radius:8px; padding:.7rem 1rem; font-weight:650; font-size:.95rem;
  }}
  .btn-primary {{ background:#0969da; color:#fff; }}
  .btn-ghost {{ color:#f0f3f6; border:1px solid #30363d; }}
  main {{ padding:2rem 1.25rem 4rem; }}
  .card, .week {{
    background:var(--card); border:1px solid var(--rule); border-radius:14px;
    padding:1.2rem 1.25rem .7rem; margin:0 0 1rem;
  }}
  .toc a {{
    display:flex; gap:.7rem; text-decoration:none; color:var(--ink);
    font-family:ui-sans-serif,system-ui,sans-serif; font-size:.94rem; padding:.32rem 0;
  }}
  .toc a span {{ color:var(--gold); min-width:1.6rem; font-variant-numeric:tabular-nums; }}
  .toc-part {{
    font-family:ui-sans-serif,system-ui,sans-serif; color:var(--gold);
    font-size:.76rem; letter-spacing:.07em; text-transform:uppercase; margin:1rem 0 .15rem;
  }}
  .eyebrow {{
    font-family:ui-sans-serif,system-ui,sans-serif; color:var(--gold);
    font-size:.78rem; letter-spacing:.05em; text-transform:uppercase; margin:0;
  }}
  h2 {{ font-size:1.55rem; line-height:1.2; margin:.15rem 0 .4rem; }}
  h2 span {{ display:block; font-size:.85rem; color:var(--muted); }}
  h3 {{ font-family:ui-sans-serif,system-ui,sans-serif; font-size:1rem; margin:1rem 0 .35rem; }}
  h4 {{ font-family:ui-sans-serif,system-ui,sans-serif; font-size:.92rem; margin:.8rem 0 .25rem; color:var(--lab); }}
  .focus {{ color:var(--muted); }}
  .lab {{
    border:1px solid #b7e0d4; background:#f3fbf8; border-radius:10px;
    padding:.4rem 1rem .7rem; margin:1rem 0;
  }}
  .checks li {{ list-style:square; }}
  footer {{ max-width:760px; margin:0 auto; padding:0 1.25rem 3rem; color:var(--muted); }}
  a {{ color:var(--accent); }}
</style>
</head>
<body>
<header class="hero"><div class="wrap">
  <p class="brand">Four-month textbook course</p>
  <h1>{html.escape(COURSE_TITLE)}</h1>
  <p>{html.escape(COURSE_SUBTITLE)}</p>
  <div class="cta">
    <a class="btn btn-primary" href="#contents">Start reading</a>
    <a class="btn btn-ghost" href="pdf/{html.escape(OUT.name)}">Download the PDF</a>
  </div>
</div></header>
<main><div class="wrap">
  <section class="card">
    <h2>How to use this course</h2>
    <p>Each week has reading and a required lab. Without the labs you will not learn enough to use GitHub with Grok Build safely. Plan 2–4 hours a week on a practice repository you own.</p>
    <h3>The four months</h3>
    <ol>{months}</ol>
  </section>
  <nav class="card toc" id="contents"><h2>Contents</h2>{''.join(toc)}</nav>
  {''.join(sections)}
  <section class="week" id="appendix">
    <p class="eyebrow">Appendix</p>
    <h2>Prompt card, review checklist, glossary</h2>
    <p>See the PDF appendix for the full prompt card, agent PR review checklist, and glossary. Keep those pages beside your keyboard during Months 3–4.</p>
  </section>
</div></main>
<footer><p>Original teaching material. Official Grok Build docs: <a href="https://docs.grok.com/build">docs.grok.com/build</a></p></footer>
</body></html>
"""
    (WEB / "index.html").write_text(page, encoding="utf-8")
    print(f"Wrote {WEB / 'index.html'}")


def main() -> None:
    pages = build_pdf()
    build_html()
    ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(OUT, ARTIFACT)
    if pages < 30:
        raise SystemExit(f"PDF unexpectedly short: {pages} pages")
    print(f"Artifact: {ARTIFACT}")


if __name__ == "__main__":
    main()
