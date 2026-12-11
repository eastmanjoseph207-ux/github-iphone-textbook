#!/usr/bin/env python3
"""Build the GitHub on iPhone 16 — 16-Week Textbook PDF."""

from pathlib import Path

from reportlab.lib.colors import Color, HexColor, white, black
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    KeepTogether,
    ListFlowable,
    ListItem,
    HRFlowable,
)

OUT = Path(__file__).resolve().parents[1] / "GitHub_on_iPhone_16_Textbook.pdf"
ARTIFACT = Path("/opt/cursor/artifacts/GitHub_on_iPhone_16_Textbook.pdf")

INK = HexColor("#1a1f2e")
ACCENT = HexColor("#238636")
MUTED = HexColor("#57606a")
RULE = HexColor("#d0d7de")
SOFT = HexColor("#f6f8fa")
WEEK_BG = HexColor("#0d1117")


def styles():
    base = getSampleStyleSheet()
    s = {
        "cover_brand": ParagraphStyle(
            "cover_brand",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=14,
            textColor=ACCENT,
            alignment=TA_CENTER,
            spaceAfter=18,
            tracking=2,
        ),
        "cover_title": ParagraphStyle(
            "cover_title",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=32,
            leading=38,
            textColor=INK,
            alignment=TA_CENTER,
            spaceAfter=12,
        ),
        "cover_sub": ParagraphStyle(
            "cover_sub",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=13,
            leading=18,
            textColor=MUTED,
            alignment=TA_CENTER,
            spaceAfter=8,
        ),
        "h1": ParagraphStyle(
            "h1",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=20,
            leading=24,
            textColor=INK,
            spaceBefore=0,
            spaceAfter=10,
        ),
        "h2": ParagraphStyle(
            "h2",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=13,
            leading=17,
            textColor=INK,
            spaceBefore=14,
            spaceAfter=6,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=15,
            textColor=INK,
            alignment=TA_JUSTIFY,
            spaceAfter=8,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10.5,
            leading=14.5,
            textColor=INK,
            leftIndent=8,
        ),
        "callout": ParagraphStyle(
            "callout",
            parent=base["Normal"],
            fontName="Helvetica-Oblique",
            fontSize=10,
            leading=14,
            textColor=MUTED,
            leftIndent=10,
            rightIndent=10,
            spaceBefore=4,
            spaceAfter=10,
        ),
        "week_label": ParagraphStyle(
            "week_label",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=11,
            textColor=ACCENT,
            spaceAfter=4,
        ),
        "toc_entry": ParagraphStyle(
            "toc_entry",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=11,
            leading=18,
            textColor=INK,
        ),
        "footer": ParagraphStyle(
            "footer",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=8,
            textColor=MUTED,
            alignment=TA_CENTER,
        ),
        "exercise": ParagraphStyle(
            "exercise",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            textColor=INK,
            leftIndent=6,
            spaceAfter=4,
        ),
    }
    return s


WEEKS = [
    {
        "num": 1,
        "title": "Set Up Your Mobile GitHub Workspace",
        "focus": "Accounts, apps, and a clean iPhone 16 setup for daily GitHub work.",
        "goals": [
            "Create or secure a GitHub account with 2FA (preferably a passkey or authenticator app).",
            "Install the official GitHub iOS app and sign in with the same account.",
            "Bookmark github.com in Safari and enable iCloud Keychain for tokens you must store.",
            "Decide which work stays in the app vs. Safari (issues/PRs vs. longer reading).",
        ],
        "lessons": [
            (
                "Why mobile GitHub matters",
                "On an iPhone 16 you can triage issues on a commute, approve small PRs between meetings, "
                "and keep notification noise under control. The goal of this course is not to replace a "
                "laptop for large code changes — it is to make review, communication, and lightweight "
                "contribution reliable from your pocket.",
            ),
            (
                "Install and sign in",
                "Download GitHub from the App Store. Sign in with username/password, then immediately "
                "enable two-factor authentication in Settings → Password and authentication on github.com. "
                "Prefer a hardware key or passkey when available; SMS is a last resort.",
            ),
            (
                "Home-screen layout",
                "Pin the GitHub app, Safari (for docs and the web UI), and Notes or Reminders for "
                "scratch checklists. Create an iOS Focus mode named “Code Review” that allows GitHub "
                "notifications and silences the rest while you are in a review block.",
            ),
        ],
        "exercises": [
            "Enable 2FA and confirm you can still open the GitHub app.",
            "Star three repos you care about so Week 2 has a feed to explore.",
            "Write a one-line personal rule: what you will never merge from a phone.",
        ],
        "checklist": [
            "GitHub app installed and signed in",
            "2FA / passkey working",
            "Safari shortcut to github.com saved",
            "Focus mode created (optional but recommended)",
        ],
    },
    {
        "num": 2,
        "title": "GitHub App Navigation Fluency",
        "focus": "Learn the app chrome so you stop hunting for buttons.",
        "goals": [
            "Use Home, Notifications, Explore, Profile, and repository tabs without hesitation.",
            "Switch accounts or organizations if you belong to more than one.",
            "Search for repositories, issues, and users from the app search field.",
        ],
        "lessons": [
            (
                "The five surfaces",
                "Home shows activity for repos you care about. Notifications is your inbox. Explore "
                "surfaces trending work. Profile is your identity and settings entry. Inside a repo, "
                "tabs cover Code, Issues, Pull Requests, Actions (when available), and more.",
            ),
            (
                "Search like a desktop user",
                "Type owner/name for a known repo. Use keywords plus filters in your head: language, "
                "org, or topic. Open results, then use the share sheet to copy links into Slack or Mail.",
            ),
            (
                "Gesture habits",
                "Swipe back to leave a deep issue thread. Pull to refresh feeds. Long-press links when "
                "you want a preview instead of a full navigation jump. These small habits cut review time.",
            ),
        ],
        "exercises": [
            "Open five repos from search and favorite (star) the ones you will revisit.",
            "Find your own profile and confirm public email / bio look professional.",
            "Practice switching between Notifications and a specific repo Issues tab.",
        ],
        "checklist": [
            "Can reach any starred repo in under 15 seconds",
            "Can find an issue by number in a known repo",
            "Know where org membership appears in the app",
        ],
    },
    {
        "num": 3,
        "title": "Repositories: Read, Watch, and Orient",
        "focus": "Treat every repo like a map before you touch Issues or PRs.",
        "goals": [
            "Read README, LICENSE, and CONTRIBUTING from the phone comfortably.",
            "Use watch settings so you only get signal, not noise.",
            "Identify default branch, open PR count, and recent release at a glance.",
        ],
        "lessons": [
            (
                "First 60 seconds in a repo",
                "Open README and skim headings. Note the default branch name (main vs master). Check "
                "whether Issues and Discussions are enabled. Glance at the latest release tag if present. "
                "This orientation prevents commenting on abandoned or archived projects.",
            ),
            (
                "Watch vs star vs fork",
                "Star bookmarks interest. Watch controls notification volume (participating, all activity, "
                "ignore). Fork is rarely useful on pure mobile workflows; leave forks for desktop cloning "
                "unless you are preparing a web-based edit later.",
            ),
            (
                "Code browsing limits",
                "The app is fine for reading short files and diffs. For large trees, prefer Safari with "
                "github.dev or wait for a laptop. On iPhone 16, landscape mode plus larger Dynamic Type "
                "can make READMEs much easier — try both.",
            ),
        ],
        "exercises": [
            "For one starred repo, summarize README purpose in two sentences in Notes.",
            "Set watch to “Participating” on a busy repo and “All” on a small one you own.",
            "Locate CONTRIBUTING.md and list the project’s preferred PR size.",
        ],
        "checklist": [
            "Can explain star vs watch",
            "Can find default branch and open PR count",
            "Know when to switch to Safari for reading",
        ],
    },
    {
        "num": 4,
        "title": "Issues: Triage, Label, and Reply",
        "focus": "Run an issue inbox from your phone without creating chaos.",
        "goals": [
            "Create a clear bug or feature issue with steps and expected behavior.",
            "Use labels, assignees, and milestones available to you.",
            "Reply with short, complete comments that move work forward.",
        ],
        "lessons": [
            (
                "Write issues that survive the commute",
                "Title = outcome or failure, not a vague noun. Body = context, steps, expected vs actual, "
                "device/OS if relevant, and screenshots from the iPhone share sheet. Attach images before "
                "you send the comment so nothing is missing.",
            ),
            (
                "Triage loop",
                "Process notifications oldest-first for your owned repos. For each issue: label, ask one "
                "clarifying question, or close as duplicate with a link. Avoid drive-by “+1” comments; "
                "use reactions when that is enough.",
            ),
            (
                "Mobile etiquette",
                "If you are mid-fix and get interrupted, save drafts when the UI allows, or paste into "
                "Notes. Never submit half a stack trace. Edit your comment if you posted too early.",
            ),
        ],
        "exercises": [
            "File one well-structured issue on a personal or practice repo.",
            "Triage five notifications: respond, unsubscribe, or mark done.",
            "Close or convert one stale issue with a polite status comment.",
        ],
        "checklist": [
            "Issue template pattern memorized",
            "Can attach a screenshot from Photos",
            "Can assign and label an issue you own",
        ],
    },
    {
        "num": 5,
        "title": "Pull Requests: Open, Describe, and Track",
        "focus": "Handle the PR lifecycle you can honestly complete on mobile.",
        "goals": [
            "Open or finish PR descriptions with summary, test plan, and risk notes.",
            "Track checks and review state without refreshing endlessly.",
            "Know which PRs are phone-safe to merge and which are not.",
        ],
        "lessons": [
            (
                "Phone-safe PR work",
                "Good mobile tasks: polish descriptions, respond to review comments, re-request review, "
                "merge trivial docs PRs after green checks. Bad mobile tasks: rewriting large diffs, "
                "force-pushes, complex conflict resolution.",
            ),
            (
                "Description quality",
                "Use a fixed template in Notes: Why / What / How tested / Risk / Screenshots. Paste into "
                "the PR body. Link related issues with Fixes #123 when appropriate so close-out is automatic.",
            ),
            (
                "Checks and merge buttons",
                "Wait for required status checks. Read failing job names before pinging authors. Prefer "
                "squash merge for small repos when that is the house style. If merge is blocked, say why "
                "in a comment instead of repeatedly tapping merge.",
            ),
        ],
        "exercises": [
            "Draft a PR description template in Notes and reuse it once.",
            "Follow one open PR until checks finish; summarize status in a comment.",
            "List three merge criteria you refuse to skip on mobile.",
        ],
        "checklist": [
            "PR template saved on device",
            "Can interpret failing vs pending checks",
            "Personal phone-merge policy written down",
        ],
    },
    {
        "num": 6,
        "title": "Code Review on a Small Screen",
        "focus": "Leave high-signal review comments from the iPhone 16 display.",
        "goals": [
            "Read a diff file-by-file and comment on exact lines.",
            "Separate blocking vs non-blocking feedback.",
            "Approve, request changes, or comment with clear intent.",
        ],
        "lessons": [
            (
                "Review order",
                "Start with the PR description and linked issue. Skim the file list for surprise paths "
                "(lockfiles, infra, auth). Then read the core logic files. Finally skim tests and docs. "
                "On a phone, fewer files per session beats shallow skimming of everything.",
            ),
            (
                "Comment craft",
                "Lead with the problem, then a suggested direction. Prefer examples over vague adjectives. "
                "Use “nit:” for optional nits so authors can prioritize. Batch related thoughts into one "
                "thread when possible.",
            ),
            (
                "Decision hygiene",
                "Approve only when you would accept the risk of shipping. Request changes when correctness, "
                "security, or data loss is in play. Comment-only when you are unsure or still reading. "
                "Never approve unread diffs out of social pressure.",
            ),
        ],
        "exercises": [
            "Review one docs PR and one small code PR; write at least two substantive comments total.",
            "Convert one vague comment you drafted into a specific, actionable one.",
            "Practice the approve / comment / request-changes decision aloud for a sample PR.",
        ],
        "checklist": [
            "Can leave an inline comment on a changed line",
            "Can finish a review (not only single comments)",
            "Has a personal definition of “blocking”",
        ],
    },
    {
        "num": 7,
        "title": "Markdown, Mentions, and Mobile Writing",
        "focus": "Write GitHub-flavored Markdown cleanly from iOS keyboards.",
        "goals": [
            "Use headings, lists, code fences, quotes, and task lists correctly.",
            "Mention teammates and link issues/PRs without breaking formatting.",
            "Build a personal snippet library in Notes or Text Replacements.",
        ],
        "lessons": [
            (
                "Markdown that renders",
                "Fenced code blocks need language tags when useful. Leave a blank line before lists. "
                "Wrap paths and identifiers in backticks. Preview in the app when available; if not, "
                "post and immediately edit if rendering looks wrong.",
            ),
            (
                "Mentions and cross-links",
                "@user notifies a person; @org/team notifies a team when you have permission. "
                "Use #123 for issues/PRs in-repo and owner/repo#123 across repos. Avoid megamentions.",
            ),
            (
                "iOS writing aids",
                "Add Text Replacements for templates: ;pr → PR skeleton, ;bug → bug report skeleton. "
                "Turn on Trackpad mode on the keyboard spacebar for precise cursor moves in long comments.",
            ),
        ],
        "exercises": [
            "Create three iOS text replacements for your common GitHub templates.",
            "Write a sample issue body using task lists and a fenced stack trace.",
            "Edit a past comment to improve Markdown readability.",
        ],
        "checklist": [
            "Text replacements installed",
            "Comfortable with backticks and fences",
            "Can link issues across repos",
        ],
    },
    {
        "num": 8,
        "title": "Notifications Mastery",
        "focus": "Turn GitHub’s firehose into a manageable iPhone inbox.",
        "goals": [
            "Configure watching and notification settings per repo.",
            "Process the Notifications tab to zero on a schedule.",
            "Use iOS notification settings so only important pings break Focus.",
        ],
        "lessons": [
            (
                "Reduce at the source",
                "Unsubscribe from threads you only glanced at. Automate watch defaults for new repos. "
                "Prefer email off + app on, or the reverse — not both — unless you have a strict reason.",
            ),
            (
                "Inbox zero ritual",
                "Twice a day: open Notifications, group by repo mentally, handle mentions first, then "
                "review requests, then the rest. Mark done liberally. Saved/notifications features change "
                "over time — learn the current “done” affordance and use it.",
            ),
            (
                "iOS system settings",
                "GitHub app → Notifications: allow badges and alerts for the Code Review Focus only. "
                "Disable lock-screen previews if PR titles can be sensitive. Use Scheduled Summary for "
                "low-priority repos if you enable Focus filters.",
            ),
        ],
        "exercises": [
            "Unsubscribe from ten noisy threads.",
            "Run one full inbox-zero session and time it.",
            "Tune iOS notification settings for GitHub under your Focus mode.",
        ],
        "checklist": [
            "Mentions never get lost",
            "No duplicate email + push for the same events",
            "Inbox ritual scheduled on calendar",
        ],
    },
    {
        "num": 9,
        "title": "Safari, github.dev, and Lightweight Edits",
        "focus": "When the native app is not enough, use the browser wisely.",
        "goals": [
            "Use Safari’s reader-friendly habits for long docs and wikis.",
            "Understand when github.dev / web editor helps on iPadOS vs iPhone.",
            "Make tiny web commits without breaking branch rules.",
        ],
        "lessons": [
            (
                "App vs Safari",
                "App wins for notifications, triage, and most reviews. Safari wins for settings pages, "
                "complex project boards, long wiki reading, and features the app has not shipped yet. "
                "Keep both signed in.",
            ),
            (
                "Tiny web edits",
                "The pencil/edit flow on github.com can fix a typo on main if you have rights — but "
                "prefer a branch + PR even for one-liners in shared repos. On iPhone, editing large files "
                "in the web UI is painful; keep changes tiny.",
            ),
            (
                "Desktop-class browser tricks",
                "Request Desktop Website only when a page is broken in mobile layout. Use tab groups "
                "named by repo. Save important settings URLs to Favorites.",
            ),
        ],
        "exercises": [
            "Fix a typo via web UI on a personal repo using a branch + PR.",
            "Create a Safari Tab Group for your top three work repos.",
            "Compare the same PR in app vs Safari; note three UI differences.",
        ],
        "checklist": [
            "Know when to jump to Safari",
            "Can open a PR from a web edit",
            "Tab group or favorites set up",
        ],
    },
    {
        "num": 10,
        "title": "Gists, Snippets, and Scratch Pads",
        "focus": "Capture and share small pieces of text without a full repo ceremony.",
        "goals": [
            "Create public and secret gists from the phone.",
            "Know when a gist is wrong (secrets, large binaries, real projects).",
            "Organize personal snippets for reuse in issues and reviews.",
        ],
        "lessons": [
            (
                "Gist roles",
                "Gists are perfect for sharing a config fragment, a log excerpt, or a sample Markdown "
                "table. They are not backups for private keys, production dumps, or full applications.",
            ),
            (
                "Secret is not private enough",
                "“Secret” gists are unlisted, not access-controlled like private repos. Never put tokens, "
                "customer data, or credentials in a gist. When in doubt, use a private repo or a password manager note.",
            ),
            (
                "Reuse",
                "Keep a personal “toolbox” repo or a Notes folder mirroring your best gist patterns so "
                "you can paste faster during reviews.",
            ),
        ],
        "exercises": [
            "Create one secret gist with a Markdown template (no sensitive data).",
            "Create one public gist that helps a teammate (e.g., PR checklist).",
            "Delete or revise an old gist that should not stay public.",
        ],
        "checklist": [
            "Can create a gist on mobile",
            "Understands secret ≠ private",
            "Has a personal snippet store",
        ],
    },
    {
        "num": 11,
        "title": "Projects, Boards, and Planning Lite",
        "focus": "Move cards and track status without needing a desktop planner day.",
        "goals": [
            "Open GitHub Projects and update item status from Safari or the app.",
            "Link issues/PRs to project fields your team uses.",
            "Run a 15-minute mobile standup update for your own items.",
        ],
        "lessons": [
            (
                "Projects on a phone",
                "Expect denser UI. Filter to “assigned to me.” Update Status and Priority fields only — "
                "leave wide board design for desktop. If the app lacks a control, fall back to Safari.",
            ),
            (
                "Issue-linked planning",
                "Every card should point at an issue or PR. Comments about status belong on the issue "
                "so history stays searchable. Use project fields for workflow state, not long prose.",
            ),
            (
                "Personal kanban",
                "Even solo, a three-column board (Todo / Doing / Done) on a private repo keeps mobile "
                "sessions focused. Cap Doing at three items.",
            ),
        ],
        "exercises": [
            "Update status on five items assigned to you.",
            "Create a personal project with a WIP limit of three.",
            "Add a missing issue link to one orphan card.",
        ],
        "checklist": [
            "Can filter project to self",
            "Can change status fields",
            "WIP limit defined",
        ],
    },
    {
        "num": 12,
        "title": "Actions, Checks, and CI From Your Pocket",
        "focus": "Read CI results well enough to unblock teammates remotely.",
        "goals": [
            "Open a workflow run and identify the failing job.",
            "Rerun failed jobs when that is the right call.",
            "Know when to stop and hand off to someone with logs on a large screen.",
        ],
        "lessons": [
            (
                "Reading a red X",
                "Open the PR Checks tab, tap the failing workflow, find the first failed step, and read "
                "the error snippet. Distinguish flaky network tests from real compile errors before you "
                "ask for a rerun.",
            ),
            (
                "Reruns and permissions",
                "Rerun failed jobs only if you understand why it might pass next time. Do not rerun to "
                "hide flakes forever — open an issue. Confirm you have Actions permissions before promising help.",
            ),
            (
                "Mobile limits",
                "Multi-thousand-line logs are hostile on a phone. Copy the error cluster into a comment "
                "or gist, then continue on a desktop if needed. Still valuable: you can unblock “is CI "
                "red?” questions in seconds.",
            ),
        ],
        "exercises": [
            "Diagnose one failing workflow and write a three-bullet summary.",
            "Rerun a failed job on a personal repo intentionally.",
            "Document your team’s flake policy in a Note.",
        ],
        "checklist": [
            "Can open logs for a failed job",
            "Knows when reruns are appropriate",
            "Has a handoff phrase for desktop-needed failures",
        ],
    },
    {
        "num": 13,
        "title": "Security Alerts and Safe Mobile Habits",
        "focus": "Respond to Dependabot and secret-scanning signals without leaking more risk.",
        "goals": [
            "Triage Dependabot PRs that are safe to merge on mobile.",
            "React correctly to secret scanning alerts (rotate, do not paste secrets).",
            "Harden the phone: screen lock, app privacy, and token hygiene.",
        ],
        "lessons": [
            (
                "Dependabot triage",
                "Read the advisory summary and the diff. Patch updates with green CI in app dependencies "
                "are often phone-mergeable. Major upgrades and auth-related packages deserve desktop review.",
            ),
            (
                "Secrets discipline",
                "If GitHub warns about a secret, rotate it immediately from a secure device. Never repost "
                "the secret in an issue. Check whether the leak is in git history and follow your org’s "
                "incident steps.",
            ),
            (
                "iPhone hardening",
                "Use a strong device passcode / Face ID. Keep the GitHub app updated. Avoid third-party "
                "clients that ask for broad PATs. Prefer fine-grained tokens with short TTL when automation "
                "is required — store them in a password manager, not Screenshots or Notes.",
            ),
        ],
        "exercises": [
            "Review one Dependabot PR and decide merge vs wait (write why).",
            "Audit Notes/Screenshots for accidental tokens and remove any.",
            "Verify Face ID / passcode settings on the iPhone 16.",
        ],
        "checklist": [
            "Dependabot decision rubric written",
            "No secrets living in Screenshots",
            "GitHub app up to date",
        ],
    },
    {
        "num": 14,
        "title": "Organizations, Teams, and Collaboration Norms",
        "focus": "Operate politely and correctly inside org permissions from mobile.",
        "goals": [
            "Understand your org role limits (read, triage, write, maintain, admin).",
            "Route reviews to the right team without spamming everyone.",
            "Follow CODEOWNERS and branch-protection realities.",
        ],
        "lessons": [
            (
                "Permission awareness",
                "If a button is missing, you may lack permission — not a bug. Do not chase elevated access "
                "casually. Triage permission is often enough for issue hygiene; write is required for merges.",
            ),
            (
                "Team mentions",
                "Use team review requests when CODEOWNERS does not auto-assign. Prefer the smallest team "
                "that can approve. On mobile, double-check the team slug before sending.",
            ),
            (
                "Branch protection",
                "Protected branches will block your merge even if the UI tempts you. Read the blocking "
                "reason: missing review, outdated branch, or required conversation resolution.",
            ),
        ],
        "exercises": [
            "List your orgs and your role in each (from Settings / membership pages).",
            "Request a review from the correct team on a practice PR.",
            "Find CODEOWNERS for a repo you use and note who owns your area.",
        ],
        "checklist": [
            "Knows own permission level per org",
            "Can request team review",
            "Can explain a branch-protection block",
        ],
    },
    {
        "num": 15,
        "title": "Speed Tools: Shortcuts, Widgets, and Routines",
        "focus": "Shave friction off daily GitHub mobile loops.",
        "goals": [
            "Build at least one iOS Shortcut for a GitHub URL or template workflow.",
            "Place useful widgets or Focus filters for review time.",
            "Define a 25-minute mobile review routine you can repeat.",
        ],
        "lessons": [
            (
                "Shortcuts ideas",
                "Open Notifications. Open “review requests for me” search URL. Paste PR template into clipboard. "
                "Log a completed review in Reminders. Keep Shortcuts simple — reliability beats cleverness.",
            ),
            (
                "Timeboxing",
                "A strong routine: 5 minutes inbox, 15 minutes one PR review, 5 minutes issue replies. "
                "Stop when the timer ends. Mobile work expands to fill anxiety; containers keep it healthy.",
            ),
            (
                "Battery and network",
                "Large diff views and video assets burn battery. On Low Power Mode, finish comments before "
                "browsing Explore. Prefer Wi-Fi for image-heavy issue threads.",
            ),
        ],
        "exercises": [
            "Create one Shortcut that opens your review-request queue.",
            "Run the 25-minute routine three weekdays in a row.",
            "Remove one low-value home-screen distraction during Focus.",
        ],
        "checklist": [
            "Shortcut working from Home Screen",
            "Routine written and timed",
            "Focus mode still tuned from Week 1",
        ],
    },
    {
        "num": 16,
        "title": "Capstone: Ship a Full Mobile Contribution",
        "focus": "Combine the whole course in one real contribution thread.",
        "goals": [
            "Complete an end-to-end loop: issue → branch/PR (web or prior desktop push) → review responses → merge or handoff.",
            "Produce a short retrospective of what is phone-viable for you.",
            "Set a sustainable ongoing mobile GitHub habit.",
        ],
        "lessons": [
            (
                "Capstone options",
                "A: docs fix PR on an open-source repo. B: full triage shift on a repo you maintain. "
                "C: review three external PRs with polished feedback. Pick one and finish it — completion "
                "matters more than ambition.",
            ),
            (
                "Evidence of done",
                "Save links: issue, PR, final merge commit or decision comment. Screenshot green checks "
                "if useful for your portfolio, but redact private org names if needed.",
            ),
            (
                "Keep the habit",
                "After the course: two mobile sessions per weekday max, inbox zero once daily, and a hard "
                "rule that large refactors wait for a keyboard. The iPhone 16 is a force multiplier for "
                "collaboration — not a tiny laptop.",
            ),
        ],
        "exercises": [
            "Complete your chosen capstone path and file the links in Notes.",
            "Write a 10-line retrospective: what stayed hard on mobile?",
            "Schedule recurring calendar blocks for the routine from Week 15.",
        ],
        "checklist": [
            "Capstone links saved",
            "Retrospective written",
            "Ongoing calendar habit scheduled",
        ],
    },
]


def bullets(items, style):
    return ListFlowable(
        [ListItem(Paragraph(i, style), leftIndent=12, bulletColor=ACCENT) for i in items],
        bulletType="bullet",
        start="•",
        leftIndent=15,
        spaceBefore=2,
        spaceAfter=8,
    )


def add_header_footer(canvas, doc):
    canvas.saveState()
    page = doc.page
    if page > 1:
        canvas.setStrokeColor(RULE)
        canvas.setLineWidth(0.5)
        canvas.line(0.75 * inch, letter[1] - 0.55 * inch, letter[0] - 0.75 * inch, letter[1] - 0.55 * inch)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(MUTED)
        canvas.drawString(0.75 * inch, letter[1] - 0.45 * inch, "GitHub on iPhone 16 — 16-Week Textbook")
        canvas.drawRightString(letter[0] - 0.75 * inch, letter[1] - 0.45 * inch, "16-week practical course")
        canvas.line(0.75 * inch, 0.55 * inch, letter[0] - 0.75 * inch, 0.55 * inch)
        canvas.drawCentredString(letter[0] / 2, 0.38 * inch, f"{page}")
    canvas.restoreState()


def build():
    s = styles()
    doc = BaseDocTemplate(
        str(OUT),
        pagesize=letter,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.8 * inch,
        bottomMargin=0.75 * inch,
        title="GitHub on iPhone 16 — 16-Week Textbook",
        author="github-iphone-textbook",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="main", frames=frame, onPage=add_header_footer)])

    story = []

    # Cover
    story.append(Spacer(1, 1.6 * inch))
    story.append(Paragraph("GITHUB · IPHONE 16 · PRACTICAL COURSE", s["cover_brand"]))
    story.append(Paragraph("GitHub on iPhone 16", s["cover_title"]))
    story.append(Paragraph("A comprehensive 16-week textbook for reviewing, triaging,<br/>and contributing from your phone.", s["cover_sub"]))
    story.append(Spacer(1, 0.35 * inch))
    story.append(HRFlowable(width="40%", thickness=2, color=ACCENT, spaceBefore=8, spaceAfter=8, hAlign="CENTER"))
    story.append(Spacer(1, 0.25 * inch))
    story.append(Paragraph("Weekly lessons · Mobile exercises · Checklists", s["cover_sub"]))
    story.append(Paragraph("Built for real collaboration habits — not laptop cosplay.", s["cover_sub"]))
    story.append(PageBreak())

    # How to use
    story.append(Paragraph("How to use this textbook", s["h1"]))
    story.append(Paragraph(
        "Each week is one focused skill. Spend 2–4 hours across the week: read the lessons, "
        "do the exercises on your iPhone 16, then clear the checklist before moving on. "
        "If a week feels easy, still complete the exercises — fluency comes from repetition under "
        "real notification pressure, not from skimming concepts.",
        s["body"],
    ))
    story.append(Paragraph(
        "This course assumes you can create a free GitHub account and install apps from the App Store. "
        "You do not need to be a professional developer. You do need willingness to leave careful "
        "written feedback and to refuse unsafe merges when the screen is too small for the risk.",
        s["body"],
    ))
    story.append(Paragraph(
        "Recommended cadence: one week of material per calendar week. Capstone in Week 16 should "
        "touch a real repository you care about.",
        s["callout"],
    ))
    story.append(PageBreak())

    # TOC
    story.append(Paragraph("Contents", s["h1"]))
    story.append(Spacer(1, 0.1 * inch))
    for w in WEEKS:
        story.append(Paragraph(f"<b>Week {w['num']:02d}</b>  —  {w['title']}", s["toc_entry"]))
    story.append(PageBreak())

    # Weeks
    for w in WEEKS:
        block = []
        block.append(Paragraph(f"WEEK {w['num']}", s["week_label"]))
        block.append(Paragraph(w["title"], s["h1"]))
        block.append(Paragraph(w["focus"], s["callout"]))
        block.append(HRFlowable(width="100%", thickness=0.6, color=RULE, spaceBefore=2, spaceAfter=10))

        block.append(Paragraph("Learning goals", s["h2"]))
        block.append(bullets(w["goals"], s["bullet"]))

        block.append(Paragraph("Lessons", s["h2"]))
        for title, body in w["lessons"]:
            block.append(Paragraph(title, s["h2"]))
            block.append(Paragraph(body, s["body"]))

        block.append(Paragraph("Exercises", s["h2"]))
        for idx, ex in enumerate(w["exercises"], 1):
            block.append(Paragraph(f"<b>{idx}.</b> {ex}", s["exercise"]))

        block.append(Paragraph("Exit checklist", s["h2"]))
        block.append(bullets(w["checklist"], s["bullet"]))

        story.append(KeepTogether(block[:3]))
        story.extend(block[3:])
        story.append(PageBreak())

    # Closing
    story.append(Paragraph("After the 16 weeks", s["h1"]))
    story.append(Paragraph(
        "You should be able to run a trustworthy mobile GitHub practice: secure sign-in, quiet "
        "notifications, crisp issues, careful reviews, and honest limits about what not to merge "
        "from a phone. Keep the Week 15 routine, revisit Week 13 security habits quarterly, and "
        "update your templates whenever your team’s PR standards change.",
        s["body"],
    ))
    story.append(Paragraph(
        "Next step: pick a standing responsibility — “docs reviewer,” “issue triage owner,” or "
        "“Dependabot first responder” — that you can honor from the iPhone 16 without burning out.",
        s["body"],
    ))
    story.append(Spacer(1, 0.3 * inch))
    story.append(HRFlowable(width="100%", thickness=0.6, color=RULE, spaceBefore=4, spaceAfter=12))
    story.append(Paragraph("End of textbook · GitHub on iPhone 16", s["cover_sub"]))

    doc.build(story)
    ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
    ARTIFACT.write_bytes(OUT.read_bytes())
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")
    print(f"Copied {ARTIFACT}")


if __name__ == "__main__":
    build()
