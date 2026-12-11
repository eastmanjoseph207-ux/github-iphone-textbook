#!/usr/bin/env python3
"""Build Mastering Cursor AI — Beginner to Master (~100 page field manual)."""

from pathlib import Path

from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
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
    Table,
    TableStyle,
)

from cursor_ai_manual_content import (
    BOOK,
    CAPSTONE,
    FAQ,
    GLOSSARY,
    INTRO,
    MASTER_CHECKLIST,
    PARTS,
    PRACTICE_LABS,
    PROMPT_PACK,
    WEEKLY_PLAN,
)

OUT = Path(__file__).resolve().parents[1] / "Mastering_Cursor_AI_Beginner_to_Master.pdf"
ARTIFACT = Path("/opt/cursor/artifacts/Mastering_Cursor_AI_Beginner_to_Master.pdf")

INK = HexColor("#1a2332")
ACCENT = HexColor("#1f6feb")
MUTED = HexColor("#5b6573")
RULE = HexColor("#d8dee6")
SOFT = HexColor("#f4f7fb")
BOX = HexColor("#e8eef7")


def styles():
    b = getSampleStyleSheet()
    return {
        "brand": ParagraphStyle(
            "brand", parent=b["Normal"], fontName="Helvetica-Bold", fontSize=11,
            textColor=ACCENT, alignment=TA_CENTER, spaceAfter=12,
        ),
        "title": ParagraphStyle(
            "title", parent=b["Normal"], fontName="Helvetica-Bold", fontSize=28,
            leading=34, textColor=INK, alignment=TA_CENTER, spaceAfter=10,
        ),
        "sub": ParagraphStyle(
            "sub", parent=b["Normal"], fontName="Helvetica", fontSize=12,
            leading=17, textColor=MUTED, alignment=TA_CENTER, spaceAfter=6,
        ),
        "h1": ParagraphStyle(
            "h1", parent=b["Heading1"], fontName="Helvetica-Bold", fontSize=16,
            leading=20, textColor=INK, spaceBefore=2, spaceAfter=8,
        ),
        "h2": ParagraphStyle(
            "h2", parent=b["Heading2"], fontName="Helvetica-Bold", fontSize=12,
            leading=15, textColor=INK, spaceBefore=10, spaceAfter=5,
        ),
        "h3": ParagraphStyle(
            "h3", parent=b["Heading3"], fontName="Helvetica-Bold", fontSize=10.5,
            leading=13, textColor=ACCENT, spaceBefore=8, spaceAfter=4,
        ),
        "body": ParagraphStyle(
            "body", parent=b["Normal"], fontName="Helvetica", fontSize=10,
            leading=14, textColor=INK, alignment=TA_JUSTIFY, spaceAfter=7,
        ),
        "bullet": ParagraphStyle(
            "bullet", parent=b["Normal"], fontName="Helvetica", fontSize=10,
            leading=13.5, textColor=INK,
        ),
        "note": ParagraphStyle(
            "note", parent=b["Normal"], fontName="Helvetica-Oblique", fontSize=9.5,
            leading=13, textColor=MUTED, spaceAfter=8,
        ),
        "part": ParagraphStyle(
            "part", parent=b["Normal"], fontName="Helvetica-Bold", fontSize=11,
            textColor=ACCENT, spaceAfter=4,
        ),
        "toc": ParagraphStyle(
            "toc", parent=b["Normal"], fontName="Helvetica", fontSize=10.5,
            leading=15, textColor=INK,
        ),
        "worksheet": ParagraphStyle(
            "worksheet", parent=b["Normal"], fontName="Helvetica", fontSize=10,
            leading=18, textColor=INK, spaceAfter=10,
        ),
        "quote": ParagraphStyle(
            "quote", parent=b["Normal"], fontName="Helvetica-Oblique", fontSize=11,
            leading=15, textColor=INK, alignment=TA_CENTER, spaceBefore=8, spaceAfter=8,
        ),
        "small": ParagraphStyle(
            "small", parent=b["Normal"], fontName="Helvetica", fontSize=9,
            leading=12, textColor=MUTED, alignment=TA_CENTER,
        ),
        "lab": ParagraphStyle(
            "lab", parent=b["Normal"], fontName="Helvetica", fontSize=10,
            leading=13.5, textColor=INK, spaceAfter=6,
        ),
    }


def bullets(items, style):
    return ListFlowable(
        [ListItem(Paragraph(i, style), leftIndent=8, bulletColor=ACCENT) for i in items],
        bulletType="bullet",
        start="•",
        leftIndent=12,
        spaceAfter=6,
    )


def numbered(items, style):
    flow = []
    for i, t in enumerate(items, 1):
        flow.append(Paragraph(f"<b>{i}.</b> {t}", style))
    return flow


def hr():
    return HRFlowable(width="100%", thickness=0.6, color=RULE, spaceBefore=4, spaceAfter=8)


def footer(canvas, doc):
    canvas.saveState()
    if doc.page > 1:
        canvas.setStrokeColor(RULE)
        canvas.setLineWidth(0.5)
        canvas.line(0.7 * inch, letter[1] - 0.52 * inch, letter[0] - 0.7 * inch, letter[1] - 0.52 * inch)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(MUTED)
        canvas.drawString(0.7 * inch, letter[1] - 0.4 * inch, "Mastering Cursor AI — Beginner to Master")
        canvas.drawRightString(letter[0] - 0.7 * inch, letter[1] - 0.4 * inch, "Field manual")
        canvas.line(0.7 * inch, 0.52 * inch, letter[0] - 0.7 * inch, 0.52 * inch)
        canvas.drawCentredString(letter[0] / 2, 0.36 * inch, str(doc.page))
    canvas.restoreState()


def callout_box(text, s):
    data = [[Paragraph(text, s["note"])]]
    t = Table(data, colWidths=[6.6 * inch])
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), BOX),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("BOX", (0, 0), (-1, -1), 0.5, RULE),
            ]
        )
    )
    return t


def worksheet_lines(s, prompts):
    out = []
    for p in prompts:
        out.append(Paragraph(f"<b>{p}</b>", s["body"]))
        out.append(Paragraph("____________________________________________________________________", s["worksheet"]))
        out.append(Paragraph("____________________________________________________________________", s["worksheet"]))
        out.append(Paragraph("____________________________________________________________________", s["worksheet"]))
        out.append(Spacer(1, 0.08 * inch))
    return out


def reflection_page(s, chapter_num, title):
    story = []
    story.append(Paragraph(f"Reflection worksheet — Chapter {chapter_num}", s["part"]))
    story.append(Paragraph(title, s["h1"]))
    story.append(Paragraph(
        "Fill this page by hand or in your learning repo. Writing is how adults lock learning in.",
        s["note"],
    ))
    story.extend(
        worksheet_lines(
            s,
            [
                "What was the most useful idea in this chapter?",
                "What still confuses me?",
                "What will I practice in the next 48 hours?",
                "One prompt I will reuse from this chapter:",
            ],
        )
    )
    story.append(PageBreak())
    return story


def build():
    s = styles()
    doc = BaseDocTemplate(
        str(OUT),
        pagesize=letter,
        leftMargin=0.7 * inch,
        rightMargin=0.7 * inch,
        topMargin=0.72 * inch,
        bottomMargin=0.68 * inch,
        title=f"{BOOK['title']} — {BOOK['subtitle']}",
        author="Cursor AI Field Manual",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="main", frames=frame, onPage=footer)])
    story = []

    # Cover
    story.append(Spacer(1, 1.5 * inch))
    story.append(Paragraph("CURSOR AI · FIELD MANUAL", s["brand"]))
    story.append(Paragraph(BOOK["title"], s["title"]))
    story.append(Paragraph(BOOK["subtitle"], s["sub"]))
    story.append(Spacer(1, 0.15 * inch))
    story.append(HRFlowable(width="40%", thickness=2.2, color=ACCENT, hAlign="CENTER"))
    story.append(Spacer(1, 0.25 * inch))
    story.append(Paragraph(BOOK["tagline"], s["sub"]))
    story.append(Spacer(1, 0.5 * inch))
    story.append(Paragraph(
        "For absolute beginners who want real skill — not buzzwords.",
        s["quote"],
    ))
    story.append(Spacer(1, 1.2 * inch))
    story.append(Paragraph("Practice edition · Teach · Do · Review · Plan", s["small"]))
    story.append(PageBreak())

    # How to read
    story.append(Paragraph("Before you start", s["h1"]))
    for title, body in INTRO:
        story.append(Paragraph(title, s["h2"]))
        story.append(Paragraph(body, s["body"]))
    story.append(callout_box(
        "Standing order you can give the AI forever: “Explain in plain English. Define new terms. "
        "When you finish a task, give me one link or file path to open next.”",
        s,
    ))
    story.append(PageBreak())

    # Roadmap
    story.append(Paragraph("8-week roadmap (recommended)", s["h1"]))
    story.append(Paragraph(
        "You can go faster or slower. This schedule targets confident operator skill in about two months "
        "of steady practice, then ongoing mastery. If you only have weekends, stretch each week to two.",
        s["body"],
    ))
    for week, detail in WEEKLY_PLAN:
        story.append(Paragraph(week, s["h3"]))
        story.append(Paragraph(detail, s["body"]))
    story.append(PageBreak())

    # TOC
    story.append(Paragraph("Contents", s["h1"]))
    for part in PARTS:
        story.append(Paragraph(f"<b>{part['part']}</b> — {part['title']}", s["toc"]))
        for ch in part["chapters"]:
            story.append(Paragraph(f"&nbsp;&nbsp;&nbsp;Chapter {ch['num']}. {ch['title']}", s["toc"]))
    story.append(Paragraph("<b>Part VII</b> — Labs, prompt pack, glossary, FAQ, capstone", s["toc"]))
    story.append(PageBreak())

    # Parts / chapters
    for part in PARTS:
        story.append(Spacer(1, 1.8 * inch))
        story.append(Paragraph(part["part"], s["brand"]))
        story.append(Paragraph(part["title"], s["title"]))
        story.append(Spacer(1, 0.3 * inch))
        story.append(HRFlowable(width="30%", thickness=2, color=ACCENT, hAlign="CENTER"))
        story.append(PageBreak())

        for ch in part["chapters"]:
            story.append(Paragraph(f"Chapter {ch['num']}", s["part"]))
            story.append(Paragraph(ch["title"], s["h1"]))
            story.append(hr())
            for title, body in ch["sections"]:
                story.append(Paragraph(title, s["h2"]))
                story.append(Paragraph(body, s["body"]))

            story.append(Paragraph("Key ideas", s["h2"]))
            story.append(bullets(ch["key_ideas"], s["bullet"]))
            story.append(Paragraph("Drills", s["h2"]))
            story.extend(numbered(ch["drill"], s["lab"]))
            story.append(Spacer(1, 0.1 * inch))
            story.append(callout_box(
                f"Chapter {ch['num']} checkpoint: Do not continue until you finished at least two drills.",
                s,
            ))
            story.append(PageBreak())

            # Extra teaching pages / worked examples per chapter for depth
            story.append(Paragraph(f"Chapter {ch['num']} — Worked example", s["h1"]))
            story.append(Paragraph(
                "Here is how a strong beginner message might look for this chapter’s theme. "
                "Copy the structure, replace the details with your own.",
                s["body"],
            ))
            example = (
                f"Goal: apply Chapter {ch['num']} ({ch['title']}). "
                f"Audience: absolute beginner adult learner. "
                f"Constraints: plain English, short steps, no jargon without definitions. "
                f"Delivery: explanation now + one practice checklist I can save to GitHub."
            )
            story.append(callout_box(example, s))
            story.append(Paragraph("What good looks like in the AI’s reply", s["h2"]))
            story.append(bullets(
                [
                    "It restates your goal correctly (or you correct it).",
                    "It defines new words the first time they appear.",
                    "It gives a small next action you can do in under 15 minutes.",
                    "It tells you exactly what to open or click.",
                ],
                s["bullet"],
            ))
            story.append(Paragraph("What bad looks like", s["h2"]))
            story.append(bullets(
                [
                    "It jumps into a huge unrelated build.",
                    "It dumps jargon with no definitions.",
                    "It gives five links and no primary next step.",
                    "It claims a tool is used that is not connected.",
                ],
                s["bullet"],
            ))
            story.append(PageBreak())

            # Practice script page
            story.append(Paragraph(f"Chapter {ch['num']} — Practice script", s["h1"]))
            story.append(Paragraph(
                "Say these out loud, then type them. Speaking first helps adults remember.",
                s["note"],
            ))
            story.extend(
                numbered(
                    [
                        f"“Teach me the core idea of Chapter {ch['num']} in under 10 sentences.”",
                        "“Quiz me with 5 questions. Wait for my answers.”",
                        "“Correct my mistakes kindly and give one more practice question.”",
                        "“Help me save today’s notes into my learning GitHub repo.”",
                    ],
                    s["lab"],
                )
            )
            story.append(Spacer(1, 0.15 * inch))
            story.append(Paragraph("Self-score (circle mentally)", s["h2"]))
            story.append(bullets(
                [
                    "1 = I only read · 2 = I tried one drill · 3 = I finished drills · 4 = I can teach it back · 5 = I reused it in a real task",
                ],
                s["bullet"],
            ))
            story.append(PageBreak())

            story.extend(reflection_page(s, ch["num"], ch["title"]))

    # Part VII supporting material
    story.append(Spacer(1, 1.8 * inch))
    story.append(Paragraph("Part VII", s["brand"]))
    story.append(Paragraph("Labs, tools, and mastery proof", s["title"]))
    story.append(PageBreak())

    story.append(Paragraph("Practice labs", s["h1"]))
    story.append(Paragraph(
        "These labs create muscle memory. Schedule two labs per week while reading Parts I–VI.",
        s["body"],
    ))
    for title, body in PRACTICE_LABS:
        story.append(Paragraph(title, s["h2"]))
        story.append(Paragraph(body, s["body"]))
        story.append(Paragraph("Lab notes / results:", s["note"]))
        story.append(Paragraph("____________________________________________________________________", s["worksheet"]))
        story.append(Paragraph("____________________________________________________________________", s["worksheet"]))
        story.append(Paragraph("____________________________________________________________________", s["worksheet"]))
    story.append(PageBreak())

    # Prompt pack — each on roomy pages
    story.append(Paragraph("The operator prompt pack", s["h1"]))
    story.append(Paragraph(
        "Copy these into a file named ai-playbook.md in your learning repo. Reuse them forever.",
        s["body"],
    ))
    for title, body in PROMPT_PACK:
        story.append(Paragraph(title, s["h2"]))
        story.append(callout_box(body, s))
        story.append(Paragraph("When I will use this:", s["note"]))
        story.append(Paragraph("____________________________________________________________________", s["worksheet"]))
        story.append(Spacer(1, 0.08 * inch))
    story.append(PageBreak())

    # Glossary
    story.append(Paragraph("Glossary", s["h1"]))
    for term, defn in GLOSSARY:
        story.append(Paragraph(f"<b>{term}</b> — {defn}", s["body"]))
    story.append(PageBreak())

    # Glossary practice
    story.append(Paragraph("Glossary practice sheets", s["h1"]))
    story.append(Paragraph("Write the definition from memory, then check.", s["note"]))
    for term, _ in GLOSSARY:
        story.append(Paragraph(f"<b>{term}</b>", s["body"]))
        story.append(Paragraph("My definition: ________________________________________________", s["worksheet"]))
        story.append(Paragraph("____________________________________________________________________", s["worksheet"]))
    story.append(PageBreak())

    # FAQ
    story.append(Paragraph("FAQ", s["h1"]))
    for q, a in FAQ:
        story.append(Paragraph(q, s["h2"]))
        story.append(Paragraph(a, s["body"]))
    story.append(PageBreak())

    # Capstone
    story.append(Paragraph(CAPSTONE["title"], s["h1"]))
    story.append(Paragraph(CAPSTONE["intro"], s["body"]))
    for title, body in CAPSTONE["missions"]:
        story.append(Paragraph(title, s["h2"]))
        story.append(Paragraph(body, s["body"]))
        story.append(Paragraph("Evidence / links / dates:", s["note"]))
        story.append(Paragraph("____________________________________________________________________", s["worksheet"]))
        story.append(Paragraph("____________________________________________________________________", s["worksheet"]))
        story.append(Paragraph("____________________________________________________________________", s["worksheet"]))
        story.append(Spacer(1, 0.1 * inch))
    story.append(PageBreak())

    # Master checklist
    story.append(Paragraph("Master checklist", s["h1"]))
    story.append(Paragraph(
        "Check each item only when you can demonstrate it, not when you merely recognize the words.",
        s["note"],
    ))
    story.append(bullets([f"☐ {i}" for i in MASTER_CHECKLIST], s["bullet"]))
    story.append(PageBreak())

    # Final coaching pages
    story.append(Paragraph("A letter to the adult beginner", s["h1"]))
    story.append(Paragraph(
        "If you are starting later than the teenagers in YouTube comments, you are not behind — "
        "you are choosing deliberate skill. This AI rewards clear thinkers. Clarity is available at every age. "
        "Your advantage is life experience: you know how to finish hard things when the instructions are honest.",
        s["body"],
    ))
    story.append(Paragraph(
        "Use the AI to learn GitHub. Use GitHub to store your cybersecurity study. Use both to build a visible "
        "record of progress. That combination is practical and powerful.",
        s["body"],
    ))
    story.append(Paragraph(
        "When confused, send: “Pause. Situation report. Plain English. What do I click next?” "
        "That one message has saved many beginners from quitting.",
        s["body"],
    ))
    story.append(PageBreak())

    story.append(Paragraph("Quick reference card", s["h1"]))
    story.append(Paragraph("Five-part request", s["h2"]))
    story.append(bullets(
        ["Goal", "Audience", "Constraints", "Inputs", "Delivery"],
        s["bullet"],
    ))
    story.append(Paragraph("Four modes", s["h2"]))
    story.append(bullets(
        ["Teach", "Do", "Review", "Plan"],
        s["bullet"],
    ))
    story.append(Paragraph("Four rescue prompts", s["h2"]))
    story.append(bullets(
        [
            "Mirror my goal before acting",
            "Situation report",
            "Correction packet",
            "One link only, plain English",
        ],
        s["bullet"],
    ))
    story.append(Paragraph("GitHub story", s["h2"]))
    story.append(bullets(
        [
            "Branch = side copy",
            "Commit = save point",
            "Pull request = proposal",
            "Merge = accept into main",
            "Green/red lines = added/removed",
        ],
        s["bullet"],
    ))
    story.append(PageBreak())

    # Daily habit pages (expand length with useful planner)
    story.append(Paragraph("30-day habit tracker", s["h1"]))
    story.append(Paragraph(
        "Each day: 20–40 minutes. Mark complete only if you typed something to the AI or GitHub — not if you only intended to.",
        s["note"],
    ))
    days = [
        "Account/security basics or glossary 10 terms",
        "Five-part formula practice (3 prompts)",
        "Teach-mode session (15 min) + quiz",
        "Save notes to learning repo",
        "Ask for situation report on your goals",
        "Do-mode tiny file task + one link delivery",
        "Rest / review flashcards",
        "GitHub: explain repo/commit/branch",
        "Create or update an Issue",
        "Markdown notes page",
        "Clone/commit/push practice (or website edit)",
        "Branch practice",
        "Open a practice PR",
        "Rest / teach-back out loud",
        "Read a PR diff; explain green/red",
        "Correction packet drill",
        "Prompt playbook v1",
        "Tutor session on a hard topic",
        "Mini-spec for a tiny tool",
        "Build smallest useful version",
        "Review mode on yesterday’s build",
        "Secrets/safety checklist",
        "Dual-track plan GitHub + study subject",
        "Lab from Part VII",
        "Capstone Mission A progress",
        "Capstone Mission B progress",
        "Capstone Mission C progress",
        "Capstone Mission D progress",
        "Capstone Mission E progress",
        "Write your ‘how I work with AI’ one-pager",
    ]
    for i, d in enumerate(days, 1):
        story.append(Paragraph(f"<b>Day {i:02d}</b> — {d}", s["lab"]))
        story.append(Paragraph("☐ Done &nbsp;&nbsp; Notes: _______________________________________________", s["worksheet"]))
        if i % 10 == 0:
            story.append(PageBreak())
            if i < 30:
                story.append(Paragraph("30-day habit tracker (continued)", s["h1"]))
    if len(days) % 10 != 0:
        story.append(PageBreak())

    # Exam-style self test
    story.append(Paragraph("Final self-test (write answers, then ask AI to grade)", s["h1"]))
    questions = [
        "What are the five parts of a strong request?",
        "Name the four modes and when to use each.",
        "What should you do if the AI builds the wrong thing?",
        "Define branch, pull request, and merge.",
        "What do green and red line numbers usually mean?",
        "List three things you should never paste into chat.",
        "What is a situation report prompt?",
        "Why is ‘one link delivery’ useful?",
        "What is the difference between teach mode and do mode?",
        "What evidence proves a do-mode task is finished?",
        "What is a mini-spec and why use one?",
        "How do you keep cybersecurity study ethical while using AI?",
        "What belongs in an AI playbook?",
        "How do you verify the AI did not invent a tool connection?",
        "What is your personal definition of AI mastery?",
    ]
    for i, q in enumerate(questions, 1):
        story.append(Paragraph(f"<b>{i}.</b> {q}", s["body"]))
        story.append(Paragraph("Answer: ______________________________________________________________", s["worksheet"]))
        story.append(Paragraph("____________________________________________________________________", s["worksheet"]))
        story.append(Paragraph("____________________________________________________________________", s["worksheet"]))
    story.append(PageBreak())

    # Closing
    story.append(Spacer(1, 1.5 * inch))
    story.append(Paragraph("You now have the map.", s["title"]))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph(
        "Open Cursor. Start Chapter 1 drills. Keep your playbook. Demand plain English. "
        "Verify by opening the result. That is the whole game.",
        s["sub"],
    ))
    story.append(Spacer(1, 0.4 * inch))
    story.append(HRFlowable(width="30%", thickness=2, color=ACCENT, hAlign="CENTER"))
    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph("End of manual · Mastering Cursor AI", s["small"]))

    doc.build(story)
    ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
    ARTIFACT.write_bytes(OUT.read_bytes())
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
