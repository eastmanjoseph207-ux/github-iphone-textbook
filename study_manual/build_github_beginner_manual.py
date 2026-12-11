#!/usr/bin/env python3
"""Build a beginner 3-month GitHub mastery manual (adult, practical)."""

from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    ListFlowable,
    ListItem,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
)

OUT = Path(__file__).resolve().parents[1] / "GitHub_Beginner_3Month_Manual.pdf"
ARTIFACT = Path("/opt/cursor/artifacts/GitHub_Beginner_3Month_Manual.pdf")

INK = HexColor("#1c2430")
ACCENT = HexColor("#0969da")
MUTED = HexColor("#57606a")
RULE = HexColor("#d0d7de")


def styles():
    b = getSampleStyleSheet()
    return {
        "brand": ParagraphStyle(
            "brand", parent=b["Normal"], fontName="Helvetica-Bold", fontSize=11,
            textColor=ACCENT, alignment=TA_CENTER, spaceAfter=12,
        ),
        "title": ParagraphStyle(
            "title", parent=b["Normal"], fontName="Helvetica-Bold", fontSize=24,
            leading=29, textColor=INK, alignment=TA_CENTER, spaceAfter=8,
        ),
        "sub": ParagraphStyle(
            "sub", parent=b["Normal"], fontName="Helvetica", fontSize=11.5,
            leading=16, textColor=MUTED, alignment=TA_CENTER, spaceAfter=5,
        ),
        "h1": ParagraphStyle(
            "h1", parent=b["Heading1"], fontName="Helvetica-Bold", fontSize=15,
            leading=19, textColor=INK, spaceBefore=2, spaceAfter=7,
        ),
        "h2": ParagraphStyle(
            "h2", parent=b["Heading2"], fontName="Helvetica-Bold", fontSize=11.5,
            leading=15, textColor=INK, spaceBefore=10, spaceAfter=4,
        ),
        "body": ParagraphStyle(
            "body", parent=b["Normal"], fontName="Helvetica", fontSize=10,
            leading=14, textColor=INK, alignment=TA_JUSTIFY, spaceAfter=6,
        ),
        "bullet": ParagraphStyle(
            "bullet", parent=b["Normal"], fontName="Helvetica", fontSize=10,
            leading=13.5, textColor=INK,
        ),
        "note": ParagraphStyle(
            "note", parent=b["Normal"], fontName="Helvetica-Oblique", fontSize=9.5,
            leading=13, textColor=MUTED, spaceAfter=7,
        ),
        "week": ParagraphStyle(
            "week", parent=b["Normal"], fontName="Helvetica-Bold", fontSize=10,
            textColor=ACCENT, spaceAfter=2,
        ),
        "toc": ParagraphStyle(
            "toc", parent=b["Normal"], fontName="Helvetica", fontSize=10.5,
            leading=16, textColor=INK,
        ),
    }


# 12 weeks = ~3 months. Adult beginner path.
WEEKS = [
    {
        "m": "Month 1 — Foundations",
        "num": 1,
        "title": "What GitHub is (and is not)",
        "time": "3–4 hours this week",
        "goal": "Understand the big picture so nothing feels mysterious.",
        "learn": [
            "GitHub is a website + tools for storing projects and collaborating with version history.",
            "Git is the underlying version-control system; GitHub is the popular home for Git projects.",
            "A repository (repo) is a project folder with history. Commits are saved checkpoints.",
            "You do not need to be a professional programmer to use GitHub well for docs, notes, scripts, or study materials.",
        ],
        "do": [
            "Create a free GitHub account at github.com if you do not have one.",
            "Turn on two-factor authentication (Settings → Password and authentication).",
            "Write in Notes: “Repo = project. Commit = save point. Branch = parallel copy of work.”",
        ],
        "done": "You can explain repo, commit, and branch in one sentence each.",
    },
    {
        "m": "Month 1 — Foundations",
        "num": 2,
        "title": "Your first repository on the website",
        "time": "3–4 hours",
        "goal": "Create and edit a repo using only the GitHub website (no command line yet).",
        "learn": [
            "README.md is the front page of a repo (written in Markdown).",
            "Public vs private: public anyone can see; private only you (and people you invite).",
            "The website editor is enough for beginners to practice safely.",
        ],
        "do": [
            "Create a private repo named learning-github.",
            "Add a README that says who you are and that this is your 3-month practice space.",
            "Edit the README twice; watch the history (Commits) grow.",
        ],
        "done": "Your learning-github repo exists and has at least 3 commits.",
    },
    {
        "m": "Month 1 — Foundations",
        "num": 3,
        "title": "Markdown: write clearly on GitHub",
        "time": "3–4 hours",
        "goal": "Make readable notes with headings, lists, links, and code ticks.",
        "learn": [
            "# Heading, ## Subheading",
            "Dashes or numbers for lists; **bold**; `inline code`; fenced code blocks with triple backticks.",
            "Links look like [label](https://example.com).",
        ],
        "do": [
            "Create notes/week03.md in your practice repo.",
            "Write a one-page summary of Weeks 1–2 using headings and a checklist.",
            "Add a link to the official GitHub Docs.",
        ],
        "done": "A Markdown file in your repo renders cleanly on github.com.",
    },
    {
        "m": "Month 1 — Foundations",
        "num": 4,
        "title": "Issues: track tasks like a pro",
        "time": "3–4 hours",
        "goal": "Use Issues as your personal to-do and learning log.",
        "learn": [
            "An Issue is a tracked discussion/task — bugs, ideas, homework, questions.",
            "Labels (bug, docs, learning) keep lists organized.",
            "Closing an issue means “this is finished,” not “delete forever.”",
        ],
        "do": [
            "Create 5 issues for the next month (example: “Learn branches”, “Make a pull request”).",
            "Add labels and close one issue after you finish a small task.",
            "Comment on an issue with what you learned — practice writing in public to yourself.",
        ],
        "done": "You can open, label, comment on, and close issues without help.",
    },
    {
        "m": "Month 2 — Real Git workflow",
        "num": 5,
        "title": "Install Git and make a local copy",
        "time": "4–5 hours",
        "goal": "Move from “website only” to working on your computer.",
        "learn": [
            "clone = download a repo to your computer.",
            "status / add / commit / push = see changes, stage them, save locally, upload to GitHub.",
            "pull = download newest changes from GitHub.",
        ],
        "do": [
            "Install Git (Mac/Windows/Linux) and sign in to GitHub (HTTPS or GitHub CLI is fine).",
            "Clone learning-github to your computer.",
            "Create a text file locally, commit it, and push it. Confirm it appears on the website.",
        ],
        "done": "You can clone, commit, and push one change end-to-end.",
    },
    {
        "m": "Month 2 — Real Git workflow",
        "num": 6,
        "title": "Branches: safe places to try ideas",
        "time": "4–5 hours",
        "goal": "Stop editing main directly; use a branch for experiments.",
        "learn": [
            "main (or master) is your stable line.",
            "A branch is a named line of work you can merge later.",
            "Branch names like practice/week06 are clear and calm.",
        ],
        "do": [
            "Create a branch practice/week06.",
            "Add a file only on that branch; commit and push the branch.",
            "View the branch on GitHub and compare it to main.",
        ],
        "done": "You can create, switch, and push a branch.",
    },
    {
        "m": "Month 2 — Real Git workflow",
        "num": 7,
        "title": "Pull requests: propose and merge changes",
        "time": "4–5 hours",
        "goal": "Use a Pull Request (PR) even when you are working alone — it builds the right habit.",
        "learn": [
            "A PR asks to merge one branch into another (usually into main).",
            "PR description should say why + what changed.",
            "Merge brings the work into main; then you can delete the branch.",
        ],
        "do": [
            "Open a PR from practice/week06 into main.",
            "Write a short description; merge it on GitHub.",
            "Confirm main has the new file; delete the old branch.",
        ],
        "done": "You have merged at least one pull request you opened.",
    },
    {
        "m": "Month 2 — Real Git workflow",
        "num": 8,
        "title": "Fix mistakes without panic",
        "time": "4–5 hours",
        "goal": "Learn the recovery moves beginners actually need.",
        "learn": [
            "If you have not committed yet: discard or restage files carefully.",
            "If you committed locally but not pushed: you can amend or make a new “fix” commit (new commits are safer while learning).",
            "Conflicts happen when two edits touch the same lines — Git asks you to choose.",
        ],
        "do": [
            "Intentionally edit the same file on two branches and create a small conflict; resolve it.",
            "Practice reading git status until it feels normal.",
            "Write a personal “oops card”: 3 steps you take when something looks wrong.",
        ],
        "done": "A conflict no longer feels like a broken computer — just a choice to finish.",
    },
    {
        "m": "Month 3 — Collaboration fluency",
        "num": 9,
        "title": "Read other people’s projects",
        "time": "4–5 hours",
        "goal": "Navigate unfamiliar repos with confidence.",
        "learn": [
            "Start at README, then look for docs/, LICENSE, and open Issues/PRs.",
            "Stars bookmark interest; Forks copy a project to your account.",
            "Code search and file finders matter more than memorizing every folder.",
        ],
        "do": [
            "Star 5 beginner-friendly repos (docs, learn-git style projects, or tools you like).",
            "For one repo, write a half-page “map” in your learning repo: purpose, main folders, how to contribute.",
            "Open one interesting Issue and summarize it in your notes (no need to comment publicly yet).",
        ],
        "done": "You can orient yourself in a new repo in under 10 minutes.",
    },
    {
        "m": "Month 3 — Collaboration fluency",
        "num": 10,
        "title": "Collaborate: reviews, forks, and etiquette",
        "time": "4–5 hours",
        "goal": "Practice polite, useful collaboration habits.",
        "learn": [
            "Fork → branch → PR is the classic open-source path for outsiders.",
            "Good comments are specific and kind; “this is wrong” without detail helps no one.",
            "Never commit secrets (passwords, API keys). If you do, rotate the secret — deleting the file is not enough.",
        ],
        "do": [
            "Fork a docs-heavy public repo (or use two of your own accounts/repos if you prefer).",
            "Make a tiny improvement (typo/docs) on a branch and open a PR — or simulate the full flow between two of your repos.",
            "Add a SECURITY note in your learning repo: “No secrets in commits.”",
        ],
        "done": "You can describe the fork → PR path and why secrets are dangerous.",
    },
    {
        "m": "Month 3 — Collaboration fluency",
        "num": 11,
        "title": "Useful extras: Projects, Actions glimpse, Pages",
        "time": "4–5 hours",
        "goal": "Touch three power features without drowning in them.",
        "learn": [
            "Projects/boards = kanban for issues.",
            "Actions = automated checks (tests) when you push/PR — you only need the idea this month.",
            "GitHub Pages can publish a simple website from a repo.",
        ],
        "do": [
            "Put your open learning issues on a simple Project board (Todo / Doing / Done).",
            "Enable GitHub Pages for a tiny index.md or docs site from your learning repo (optional but motivating).",
            "Open the Actions tab on any public repo and read one green/red check at a high level.",
        ],
        "done": "You know what Projects, Actions, and Pages are for — even if you are not an expert yet.",
    },
    {
        "m": "Month 3 — Collaboration fluency",
        "num": 12,
        "title": "Capstone: your GitHub operating system",
        "time": "5–6 hours",
        "goal": "Prove mastery with one complete personal workflow you will keep using.",
        "learn": [
            "Mastery at 3 months means reliable habits, not knowing every advanced command.",
            "Your “operating system”: where ideas become issues, branches, PRs, and merged history.",
            "Next learning (later): rebase, monorepos, advanced Actions — only after this feels easy.",
        ],
        "do": [
            "Create a capstone repo (example: personal-knowledge-base or cybersecurity-study-notes).",
            "Use issues + branches + at least 3 PRs merged to main with clean Markdown docs.",
            "Write MASTER_CHECKLIST.md: account secure, clone/commit/push, branch/PR/merge, conflict resolved once, no secrets, one collaboration flow.",
            "Check every box yourself.",
        ],
        "done": "You can run GitHub for real projects without freezing — and you have a portfolio repo to show it.",
    },
]


def bullets(items, style):
    return ListFlowable(
        [ListItem(Paragraph(i, style), leftIndent=10, bulletColor=ACCENT) for i in items],
        bulletType="bullet",
        start="•",
        leftIndent=14,
        spaceAfter=5,
    )


def footer(canvas, doc):
    canvas.saveState()
    if doc.page > 1:
        canvas.setStrokeColor(RULE)
        canvas.setLineWidth(0.5)
        canvas.line(0.7 * inch, letter[1] - 0.55 * inch, letter[0] - 0.7 * inch, letter[1] - 0.55 * inch)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(MUTED)
        canvas.drawString(0.7 * inch, letter[1] - 0.42 * inch, "GitHub Beginner Manual — 3 Months")
        canvas.drawRightString(letter[0] - 0.7 * inch, letter[1] - 0.42 * inch, "Adult learner path")
        canvas.line(0.7 * inch, 0.55 * inch, letter[0] - 0.7 * inch, 0.55 * inch)
        canvas.drawCentredString(letter[0] / 2, 0.38 * inch, str(doc.page))
    canvas.restoreState()


def build():
    s = styles()
    doc = BaseDocTemplate(
        str(OUT),
        pagesize=letter,
        leftMargin=0.7 * inch,
        rightMargin=0.7 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.7 * inch,
        title="GitHub Beginner 3-Month Manual",
        author="Study Manual",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="main", frames=frame, onPage=footer)])
    story = []

    story.append(Spacer(1, 1.4 * inch))
    story.append(Paragraph("BEGINNER · PRACTICAL · 12 WEEKS", s["brand"]))
    story.append(Paragraph("GitHub Mastery Manual", s["title"]))
    story.append(Paragraph("A clear 3-month path for adult beginners", s["sub"]))
    story.append(Paragraph("No fluff. Weekly practice. Real confidence.", s["sub"]))
    story.append(Spacer(1, 0.2 * inch))
    story.append(HRFlowable(width="35%", thickness=2, color=ACCENT, hAlign="CENTER"))
    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph("Built for someone starting fresh who wants skill, not jargon.", s["sub"]))
    story.append(PageBreak())

    story.append(Paragraph("Who this is for", s["h1"]))
    story.append(Paragraph(
        "This manual is for beginners — including adults returning to tech learning later in life. "
        "You do not need a computer-science degree. You need curiosity, a computer with internet, "
        "and about 3–5 hours a week for 12 weeks. Age is not a barrier; inconsistent practice is.",
        s["body"],
    ))
    story.append(Paragraph(
        "Promise of this plan: after 3 months you will confidently create repos, write Markdown, "
        "use issues, clone/commit/push, branch, open and merge pull requests, fix a simple conflict, "
        "and keep a clean personal workflow. That is real GitHub fluency for work and study.",
        s["body"],
    ))
    story.append(Paragraph(
        "How to study: do the week in order. Do not binge Week 12 on day one. Type the commands/"
        "clicks yourself — watching alone does not build mastery.",
        s["note"],
    ))

    story.append(Paragraph("Three-month map", s["h2"]))
    story.append(bullets(
        [
            "Month 1 (Weeks 1–4): account, website repos, Markdown, Issues",
            "Month 2 (Weeks 5–8): Git on your computer, branches, pull requests, fixing mistakes",
            "Month 3 (Weeks 9–12): reading projects, collaboration, useful extras, capstone portfolio repo",
        ],
        s["bullet"],
    ))
    story.append(PageBreak())

    story.append(Paragraph("Contents", s["h1"]))
    for w in WEEKS:
        story.append(Paragraph(f"<b>Week {w['num']:02d}</b> — {w['title']}", s["toc"]))
    story.append(PageBreak())

    current_m = None
    for w in WEEKS:
        if w["m"] != current_m:
            current_m = w["m"]
            story.append(Paragraph(current_m, s["week"]))
        story.append(Paragraph(f"Week {w['num']}. {w['title']}", s["h1"]))
        story.append(Paragraph(f"Time: {w['time']} · Goal: {w['goal']}", s["note"]))
        story.append(HRFlowable(width="100%", thickness=0.5, color=RULE, spaceBefore=1, spaceAfter=6))
        story.append(Paragraph("Learn", s["h2"]))
        story.append(bullets(w["learn"], s["bullet"]))
        story.append(Paragraph("Do this week", s["h2"]))
        story.append(bullets(w["do"], s["bullet"]))
        story.append(Paragraph("You’re done when", s["h2"]))
        story.append(Paragraph(w["done"], s["body"]))
        story.append(PageBreak())

    story.append(Paragraph("After 3 months", s["h1"]))
    story.append(Paragraph(
        "Keep one standing habit: every learning project gets a repo, issues for tasks, and PRs into main. "
        "If you are also studying cybersecurity (for example PenTest+), store your notes and lab write-ups "
        "in GitHub using this same system — that is how professionals keep evidence of growth.",
        s["body"],
    ))
    story.append(Paragraph("Master checklist (print or copy into your capstone repo)", s["h2"]))
    story.append(bullets(
        [
            "2FA enabled on GitHub",
            "Can create public and private repos",
            "Comfortable with Markdown READMEs",
            "Uses Issues for tasks",
            "Can clone / add / commit / push / pull",
            "Uses branches instead of editing main blindly",
            "Can open, describe, and merge a pull request",
            "Has resolved one merge conflict",
            "Never commits secrets; knows to rotate if leaked",
            "Has a capstone repo with clean history",
        ],
        s["bullet"],
    ))
    story.append(Spacer(1, 0.2 * inch))
    story.append(HRFlowable(width="100%", thickness=0.5, color=RULE))
    story.append(Spacer(1, 0.15 * inch))
    story.append(Paragraph("End of manual — start Week 1 today.", s["sub"]))

    doc.build(story)
    ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
    ARTIFACT.write_bytes(OUT.read_bytes())
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
