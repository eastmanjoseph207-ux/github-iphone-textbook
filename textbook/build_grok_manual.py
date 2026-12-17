#!/usr/bin/env python3
"""Build the Grok Build Textbook Manual as a PDF and a browser reader.

Original teaching manual. Product behavior is summarized from public Grok Build
docs and can change; the book points readers at https://docs.grok.com/build.
"""

from __future__ import annotations

import html
import re
import shutil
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
    ListFlowable,
    ListItem,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Grok_Build_Textbook_Manual.pdf"
WEB = ROOT / "web" / "grok-build"
ARTIFACT = Path("/opt/cursor/artifacts/Grok_Build_Textbook_Manual.pdf")

INK = HexColor("#1c1917")
ACCENT = HexColor("#1e3a5f")
GOLD = HexColor("#9a3412")
MUTED = HexColor("#57534e")
RULE = HexColor("#e7e5e4")
SOFT = HexColor("#f5f5f4")

DOCS = "https://docs.grok.com/build"


def rich(text: str) -> str:
    """Escape text, then allow **bold** and `code` markers."""
    escaped = (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escaped)
    escaped = re.sub(
        r"`([^`]+)`",
        r'<font face="Courier" size="9">\1</font>',
        escaped,
    )
    return escaped


def styles():
    base = getSampleStyleSheet()
    return {
        "brand": ParagraphStyle(
            "brand",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=11,
            textColor=GOLD,
            alignment=TA_CENTER,
            spaceAfter=14,
            tracking=1.2,
        ),
        "title": ParagraphStyle(
            "title",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=28,
            leading=34,
            textColor=INK,
            alignment=TA_CENTER,
            spaceAfter=10,
        ),
        "sub": ParagraphStyle(
            "sub",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=12,
            leading=17,
            textColor=MUTED,
            alignment=TA_CENTER,
            spaceAfter=6,
        ),
        "h1": ParagraphStyle(
            "h1",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=16,
            leading=20,
            textColor=INK,
            spaceBefore=2,
            spaceAfter=8,
        ),
        "h2": ParagraphStyle(
            "h2",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=15,
            textColor=INK,
            spaceBefore=11,
            spaceAfter=4,
        ),
        "part": ParagraphStyle(
            "part",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=10,
            textColor=GOLD,
            spaceAfter=3,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            textColor=INK,
            alignment=TA_JUSTIFY,
            spaceAfter=7,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10,
            leading=13.5,
            textColor=INK,
        ),
        "note": ParagraphStyle(
            "note",
            parent=base["Normal"],
            fontName="Helvetica-Oblique",
            fontSize=9.5,
            leading=13,
            textColor=MUTED,
            spaceBefore=1,
            spaceAfter=8,
        ),
        "toc": ParagraphStyle(
            "toc",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=11,
            leading=15,
            textColor=INK,
            spaceBefore=2,
        ),
        "toc_part": ParagraphStyle(
            "toc_part",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=10,
            textColor=GOLD,
            spaceBefore=10,
            spaceAfter=2,
        ),
        "prompt": ParagraphStyle(
            "prompt",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=13,
            textColor=INK,
            backColor=SOFT,
            borderPadding=6,
            spaceBefore=2,
            spaceAfter=8,
        ),
        "label": ParagraphStyle(
            "label",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=10,
            textColor=ACCENT,
            spaceBefore=6,
            spaceAfter=3,
        ),
    }


CHAPTERS = [
    {
        "part": "Part I · Get set up",
        "num": 1,
        "title": "What Grok Build is",
        "focus": "One agent, three places you can run it.",
        "goals": [
            "Name the three surfaces: the desktop Agents Window, the grok terminal, and cloud agents.",
            "Describe what the agent does on a task: read the project, use tools, edit, and hand the result back.",
            "Decide which surface fits a task you have this week.",
        ],
        "lessons": [
            (
                "A coding agent, not a chat box",
                "Grok Build takes a task in plain language and works through it. It searches the project, reads files, edits code, runs commands, and can check a running app. You stay responsible for the result. The useful habit is to name the outcome you want, then review the change the way you would review a teammate's pull request.",
            ),
            (
                "Three surfaces, one job",
                "The Agents Window is the desktop app: an editor with the agent beside the code. The terminal UI is the grok command in a project folder, including headless runs for scripts. Cloud agents run on their own virtual machine, clone the repo, test the change, and open a pull request. You can start those from the desktop app, the web app, the iOS app, Slack, GitHub, Bitbucket, Linear, or the API. Android can install the web app as a Chrome progressive web app.",
            ),
            (
                "What 'done' looks like",
                "A finished task has a diff you can read, a check you can trust (tests, the typechecker, or a click-through), and a sentence that says what changed. On your machine, that lands in the open files. In the cloud, it lands on a branch and a pull request, often with screenshots or a short video. If you cannot tell whether it worked, the task is not finished yet.",
            ),
        ],
        "prompts": [],
        "practice": [
            "Write one sentence: which surface you will use first, and why.",
            "List two tasks you will keep on your own machine and one you would hand to a cloud agent.",
            "Write your personal definition of done for a small documentation change.",
        ],
        "checklist": [
            "Can name the desktop app, the grok command, and cloud agents",
            "Can say what the agent is allowed to change",
            "Have a one-line definition of done",
        ],
    },
    {
        "part": "Part I · Get set up",
        "num": 2,
        "title": "Install and sign in",
        "focus": "Get both the desktop app and the terminal command working.",
        "goals": [
            "Install the Agents Window and sign in.",
            "Install the grok command and sign in from a terminal.",
            "Know the sign-in path for SSH and for scripts.",
        ],
        "lessons": [
            (
                "Desktop app",
                "Download Grok Build for your system from the docs download page, install it, and sign in the first time it opens. On a Mac, drag the app into Applications. On Windows, run the installer. On Linux, prefer the apt or dnf package when it is offered; an AppImage is the portable fallback. Then use File, then Open Folder, and choose a real project. An empty window teaches you nothing.",
            ),
            (
                "The grok command",
                "On macOS, Linux, or WSL, install with curl -fsSL https://x.ai/cli/unified/install.sh | bash. On Windows PowerShell, use irm https://x.ai/cli/unified/install.ps1 | iex. Open a new terminal, cd into a project, and run grok. The first launch opens a browser to sign in. If the shell cannot find grok, you are still in the old terminal session. Update later with grok update. The terminal needs macOS or glibc Linux; Alpine and other musl systems are not supported. On Windows, use PowerShell or WSL.",
            ),
            (
                "When there is no browser",
                "On your own machine, grok is enough. Over SSH, sign in with grok login --device-auth and approve the device code. In CI or a script, set the XAI_API_KEY environment variable instead of trying to open a browser. Treat that key like any other secret: put it in the CI secret store, not in the repo.",
            ),
        ],
        "prompts": [
            "Explain this repo.",
        ],
        "practice": [
            "Install one surface you do not already use.",
            "Sign in and run the prompt above in a project you know well.",
            "If you use SSH, complete device login once and confirm a second session stays signed in.",
        ],
        "checklist": [
            "Desktop app opens a local folder",
            "grok starts inside a project folder",
            "You know where an API key would live for a script",
        ],
    },
    {
        "part": "Part I · Get set up",
        "num": 3,
        "title": "Your first useful change",
        "focus": "Explain the repo, pick a small edit, and review it.",
        "goals": [
            "Open the agent and ask for a map of the codebase.",
            "Choose one low-risk change and have the agent make it.",
            "Read the diff before you keep it.",
        ],
        "lessons": [
            (
                "Open the agent",
                "In the desktop app, press Cmd+I on a Mac or Ctrl+I on Windows and Linux. Ask for a map before you ask for an edit. A good first prompt is below. The agent should name entry points and the files you ought to read. If the summary is vague, point at the README or the main file with @ and ask again. In the terminal, the same sentence works at the grok prompt.",
            ),
            (
                "Make one small edit",
                "After you trust the map, ask for three small, safe improvements and tell it to wait. Pick one. Good first edits are copy, a broken link, a missing empty state, or a test for behavior that already exists. Say what 'correct' looks like. Press Stop if it wanders into a rewrite you did not ask for, then restate the smaller task.",
            ),
            (
                "Watch the diff",
                "Edits show up as they happen. Read them. Then ask the agent to run the checks the project already has: tests, the typechecker, lint, or a local build. You are teaching yourself the loop you will use on every larger task: ask, watch, verify, keep or undo.",
            ),
        ],
        "prompts": [
            "Explain this codebase. Point me to the main entry points, key modules, and anything I should read before making changes.",
            "Suggest three small, safe improvements. Explain the tradeoff of each and wait for me to choose one.",
        ],
        "practice": [
            "Get a codebase summary you could repeat to a teammate in under a minute.",
            "Accept one of the three suggestions and reject the other two out loud.",
            "Run one existing check after the edit and write down the command.",
        ],
        "checklist": [
            "Can open the agent with the keyboard",
            "Have a written map of one repo",
            "Have reviewed one agent diff from start to end",
        ],
    },
    {
        "part": "Part II · Steer the work",
        "num": 4,
        "title": "Choose a mode",
        "focus": "Agent, Ask, Plan, and Debug do different jobs.",
        "goals": [
            "Match a task to Agent, Ask, Plan, or Debug.",
            "Switch modes from the picker or with Shift+Tab.",
            "Know when a mode change starts a fresh context.",
        ],
        "lessons": [
            (
                "Four modes",
                "Agent is the default. It can edit files, build features, refactor, and fix bugs. Ask is read-only: use it to understand a design without touching files. Plan researches the codebase, asks questions, and writes a plan you approve before implementation. Debug is for bugs you can reproduce but cannot see from reading: race conditions, leaks, and regressions. It forms hypotheses, adds logs, asks you to reproduce the bug, then makes a small fix and removes the instrumentation.",
            ),
            (
                "How to switch",
                "Use the mode picker in the agent panel, or press Shift+Tab. In the Agents Window, each mode has its own context, so switching starts a fresh context. Pick the mode before you paste the long bug report. Start a new chat when you start a new task. Rules still apply in every mode.",
            ),
            (
                "Plan, then build",
                "Use Plan when there is more than one reasonable design, when many files will change, or when you want to approve the approach. Skip it for a rename, a typo, or a bug with an obvious line. On the desktop, the plan is saved in your home directory; use Save to workspace if the team should keep it. In the terminal, /plan or Shift+Tab enters Plan mode. Only Markdown may be edited until you approve. On the approval screen, a approves, s asks for changes, c comments on a line, and q quits. Auto-approve does not skip that review. The shell can still write files, so read commands while a plan is open.",
            ),
        ],
        "prompts": [
            "Add a dark-mode toggle to Settings. It should persist across reloads and follow the system theme on first visit. Plan the approach and wait for approval before editing other files.",
        ],
        "practice": [
            "Take one real bug and decide: Agent, Ask, Plan, or Debug. Write the reason in one line.",
            "Run Ask on a module you find confusing and stop when you can sketch it.",
            "If a task spans several files, start in Plan and edit the plan before you approve it.",
        ],
        "checklist": [
            "Can pick a mode without guessing",
            "Know Shift+Tab and the mode picker",
            "Have approved or rejected one plan",
        ],
    },
    {
        "part": "Part II · Steer the work",
        "num": 5,
        "title": "Write a task the agent can finish",
        "focus": "Outcome, location, constraints, and a check.",
        "goals": [
            "Include outcome, place, constraints, and how to verify in every task.",
            "Point at files with @ and at a selection with the keyboard.",
            "Paste real errors instead of describing them from memory.",
        ],
        "lessons": [
            (
                "The four-part task",
                "A weak prompt says 'clean this up.' A finishable prompt says what should be true when you are done, which screen or module is in scope, what must not change, and which command or click proves it. One task per chat. If you need a second feature, start a new chat so the first diff stays reviewable.",
            ),
            (
                "Point at the code",
                "Type @ and choose a file or folder, such as @src/components/. The agent can search on its own, but a pointer saves a wrong turn. Select code and press Cmd+L or Cmd+K on a Mac, or Ctrl+L or Ctrl+K on Windows and Linux, to drop those lines into the agent input. Paste the stack trace. Name the expected behavior next to the actual behavior.",
            ),
            (
                "Constraints are part of the task",
                "Say 'match the existing button component,' 'do not add a dependency,' or 'leave the public API unchanged' when that is what you mean. Say 'wait for me to choose' when you want options. The agent can also search earlier conversations when it needs something you discussed before. You do not have to remember which chat that was.",
            ),
        ],
        "prompts": [
            "The settings page throws TypeError: Cannot read properties of undefined (reading 'profile') for a signed-out visitor. Expected: a sign-in prompt, not a crash. Find the cause, fix it, and run the existing tests.",
        ],
        "practice": [
            "Rewrite a vague request you have made before into the four-part shape.",
            "Attach one file with @ and one selection with the keyboard.",
            "Give a task that says 'do not edit yet' and confirm the agent waits.",
        ],
        "checklist": [
            "Every task you send has a check",
            "You can attach a file and a selection",
            "You keep one task in one chat",
        ],
    },
    {
        "part": "Part II · Steer the work",
        "num": 6,
        "title": "Review, roll back, and keep Git",
        "focus": "The diff is the product. Checkpoints are a local undo.",
        "goals": [
            "Review an agent diff the way you review a teammate's change.",
            "Restore a checkpoint without confusing it with Git.",
            "Re-run the project's own checks before you keep the work.",
        ],
        "lessons": [
            (
                "Read before you keep",
                "The agent applies edits as it works. Scroll the diff. Look for surprise files: lockfiles, config, auth, and migrations. Ask it to explain any hunk you do not understand. The desktop app can also run Find Issues over the edits and flag problems before you commit. If the change is wrong, say what is wrong. A precise follow-up beats a stack of 'try again.'",
            ),
            (
                "Checkpoints undo files, not the chat",
                "The agent snapshots the codebase before large edits. Hover an earlier message and use Restore Checkpoint to put files back as they were at that point. You can preview a checkpoint from the timeline first. Restoring does not delete messages. To shorten the conversation, fork the chat from an earlier message. Checkpoints live on the machine and are separate from Git. Use them to undo an agent detour. Use Git for anything you need to keep.",
            ),
            (
                "Verify, then commit yourself",
                "Ask for the tests, lint, or build the repo already documents. Read the output. Commit when you would commit a human change, with a message that says why. Do not treat a green agent sentence as a test run. If you are in a cloud agent, the handoff is a branch and a pull request. Read that diff too.",
            ),
        ],
        "prompts": [
            "Review the uncommitted diff. List bugs, missing tests, and anything unsafe to merge. Do not edit files.",
        ],
        "practice": [
            "Restore one checkpoint on a scratch change, then confirm the files reverted.",
            "Find one hunk you would not merge and say why.",
            "Commit one accepted change with your own message, or discard it on purpose.",
        ],
        "checklist": [
            "Can restore a checkpoint",
            "Know checkpoints are not Git history",
            "Ran one project check and read the result",
        ],
    },
    {
        "part": "Part III · Teach your project",
        "num": 7,
        "title": "Rules and AGENTS.md",
        "focus": "Put standing instructions where every new chat can see them.",
        "goals": [
            "Choose user rules, team rules, project rules, or AGENTS.md for a given instruction.",
            "Write a short rule that would have prevented a repeated mistake.",
            "Know which files each surface actually reads.",
        ],
        "lessons": [
            (
                "Rules exist because chats forget",
                "A new conversation does not remember the last one. Rules are instructions included at the start of the context. User rules live in Customize, then Rules, and follow you across projects. Use them for how you like to work. Team rules, on Team and Enterprise plans, are managed in the dashboard. They apply across repos. Precedence when guidance conflicts is team, then project, then user. An admin can enforce a team rule so members cannot turn it off. Project rules and AGENTS.md belong in Git so the whole team shares them.",
            ),
            (
                "Project rules in the Agents Window",
                "Put .mdc files in .cursor/rules. A plain .md file in that folder is ignored by the desktop rules system. Four types come from the frontmatter. alwaysApply: true includes the rule every chat. A glob with alwaysApply: false attaches the rule when a matching file is in context. A description with alwaysApply: false lets the agent pull the rule in when it is relevant. With neither a glob nor a description, the rule applies only when you @-mention it. Create one with /create-rule, or from Customize. Keep a rule under a few hundred lines, with concrete examples. Add a rule when the same mistake happens twice, not before.",
            ),
            (
                "AGENTS.md is the shared path",
                "AGENTS.md is plain Markdown in the repo root or in a subdirectory. Both the desktop app and the terminal read it. Nested files apply to that directory and its children, and the closer file wins on a conflict. Use it for build commands, test commands, and architecture notes the agent cannot guess. The terminal does not read .mdc files. It does read every *.md file in .grok/rules/, and plain *.md files dropped in .cursor/rules/ or .claude/rules/. If a rule must work on both surfaces, put it in AGENTS.md or keep a Markdown copy under .grok/rules/. Rules do not change Tab completions.",
            ),
        ],
        "prompts": [
            "Add an AGENTS.md that states how to install dependencies, how to run tests, and two conventions this repo already follows. Quote the conventions from the code. Do not invent new style rules.",
        ],
        "practice": [
            "Write one user rule in a sentence, such as how comments should sound.",
            "Add one always-on project instruction that names the test command.",
            "Point a file-scoped rule at a single directory you care about.",
        ],
        "checklist": [
            "Know the four project-rule types",
            "Have one instruction checked into the repo",
            "Know .mdc and AGENTS.md are not the same mechanism",
        ],
    },
    {
        "part": "Part III · Teach your project",
        "num": 8,
        "title": "Skills and extra context",
        "focus": "Teach a procedure once, and attach it when the task needs it.",
        "goals": [
            "Explain how a skill differs from a rule.",
            "Put a skill where the surface you use can find it.",
            "Invoke a skill for one message, or keep it for a session.",
        ],
        "lessons": [
            (
                "Skills are procedures",
                "A rule is standing guidance. A skill is a folder the agent can load when the task matches: a SKILL.md plus optional scripts, templates, and references. The agent sees the skill names and descriptions and pulls in the details when they matter, which keeps unused instructions out of the prompt. You can also type / and choose the skill. That attaches it to one message. To keep it for the whole session, use it as a custom mode: Option+Enter on a Mac, or Alt+Enter on Windows.",
            ),
            (
                "Where skills live",
                "The desktop app discovers project skills in .agents/skills/ and .cursor/skills/, and personal skills in ~/.agents/skills/ and ~/.cursor/skills/. The terminal looks in .grok/skills/ and ~/.grok/skills/, and also reads ~/.agents/skills/. That home folder is the one both surfaces share. Commit a project skill when the procedure belongs to the repo, such as how to debug one service. Keep a personal skill on your machine when it is only your workflow.",
            ),
            (
                "What to put in them",
                "Write the steps a new teammate would need: which command starts the app, which URL to open, which fixture to load, when not to use the skill. Point at files instead of pasting the whole codebase. Do not paste a style guide the linter already enforces. On cloud agents, skills and AGENTS.md matter even more, because the machine has no memory of how you usually run the app. Tell it how to test, or it will stop at a diff you cannot trust.",
            ),
        ],
        "prompts": [],
        "practice": [
            "Find one repeated procedure in your work and outline it as five steps.",
            "Save that procedure as a skill in the directory for the surface you use.",
            "Invoke it once with / and once by describing a task that should trigger it.",
        ],
        "checklist": [
            "Can tell a skill from a rule",
            "Know the shared path ~/.agents/skills/",
            "Have invoked one skill with /",
        ],
    },
    {
        "part": "Part IV · Other surfaces",
        "num": 9,
        "title": "Work in the terminal",
        "focus": "The same agent, without leaving the shell.",
        "goals": [
            "Start grok, ask a question, and point at a file.",
            "Use the mode keys and the plan-approval keys.",
            "Run one headless prompt with grok -p.",
        ],
        "lessons": [
            (
                "A session",
                "From the project root, run grok. Ask it to explain the repo, then point at a file with @. The transcript shows the files it reads. Shift+Tab cycles modes. Ctrl+. opens the shortcut list. Ctrl+R resumes a session, Ctrl+W starts a new worktree, and Ctrl+Q quits. /usage shows credit usage. /feedback sends product feedback. If a task looks ambiguous, the agent may enter Plan mode on its own. That is not a permission prompt. Leave with Shift+Tab when idle, or q on the approval screen.",
            ),
            (
                "Plans, tools, and MCP",
                "Reopen a saved plan with /view-plan. Approve only when the steps match the change you want. MCP servers you add sit beside the built-in tools. grok mcp list shows them, and grok mcp doctor checks that they connect. A tool the agent cannot reach is a tool it will invent a workaround for, so connect the issue tracker or docs search you actually want it to use.",
            ),
            (
                "Scripts and CI",
                "grok -p \"Explain this codebase\" runs without the interactive UI. Add --output-format streaming-json when another program needs to read the stream. Keep headless prompts as specific as chat prompts, and point them at a checkout that already has dependencies installed. Authenticate with XAI_API_KEY. Do not put the key in the command line of a shared script if your process list is visible to other users; export it from the secret store instead.",
            ),
        ],
        "prompts": [
            "@README.md Walk me through this file.",
        ],
        "practice": [
            "Complete one explain-and-edit loop entirely in grok.",
            "Open the shortcut list with Ctrl+. and try resume.",
            "Run one grok -p prompt and read the output in the terminal.",
        ],
        "checklist": [
            "Can start and quit grok",
            "Can approve or quit a plan from the keyboard",
            "Have run one headless prompt",
        ],
    },
    {
        "part": "Part IV · Other surfaces",
        "num": 10,
        "title": "Cloud agents",
        "focus": "Give the agent a computer, then review the pull request.",
        "goals": [
            "Explain why a cloud agent needs an environment, not just a repo URL.",
            "Start a cloud agent and find the branch it pushed.",
            "Put secrets in the dashboard, not in the prompt.",
        ],
        "lessons": [
            (
                "A machine of its own",
                "A cloud agent runs in an isolated VM with the repos, dependencies, secrets, and network access you configured. It can build, test, and use a desktop and browser. It works on a separate branch and pushes it for review. You can run many at once, and your laptop can sleep. Teammates can steer the same agent from Slack, Microsoft Teams, Jira, Linear, or GitHub. Agents started from those shared surfaces run under a team service account so personal secrets stay off the machine. Each follow-up still uses the sender's own MCP connections, approvals, and billing.",
            ),
            (
                "Set up the environment first",
                "An admin connects source control: GitHub (cloud or Enterprise Server), GitLab (cloud or self-hosted), Bitbucket Cloud, or Azure DevOps. You need write access to the repo. Create an environment from the Cloud Agents dashboard. The recommended path is agent-led setup: connect the repos, add secrets the install needs, review the install scripts, save, and confirm the Build succeeded. You can also use a snapshot or a Dockerfile described in .cursor/environment.json. New agents start from that Build. If tests need a command, put it in AGENTS.md or a skill. Multi-repo environments fit work that spans a frontend and a backend.",
            ),
            (
                "Secrets, artifacts, and access",
                "Add secrets in the Cloud Agents dashboard. They are injected when an agent starts. An agent that is already running will not see a secret you add later; start a new one. Prefer that dashboard over baking .env files into a snapshot. The agent can attach screenshots, videos, and logs to the pull request. You can also take the remote desktop, try the change yourself, and hand control back. Cloud agents are on eligible paid plans. On current plans that means Premium and above, Teams, and Enterprise. Free and Plus do not include them. Legacy Start, Pro, Pro+, and Ultra plans include them too. You will be asked for a spend limit the first time.",
            ),
        ],
        "prompts": [
            "Add an empty state to the invoice list when there are no invoices. Match the existing empty-state component. Run the test suite. Open a pull request and write what you tested.",
        ],
        "practice": [
            "Open the Cloud Agents dashboard and see whether an environment and a successful Build exist.",
            "If they do, start one small task and read the pull request without merging it.",
            "Name one secret the app needs and confirm it is in the dashboard, not in the chat.",
        ],
        "checklist": [
            "Source control is connected",
            "A Build has succeeded for the environment",
            "You can find a cloud agent's branch and artifacts",
        ],
    },
    {
        "part": "Part IV · Other surfaces",
        "num": 11,
        "title": "Start work from where you already are",
        "focus": "Kick off a cloud agent without opening the editor.",
        "goals": [
            "Start an agent from the desktop Cloud option, the web, or a comment.",
            "Write a kickoff that includes scope and a test.",
            "Know who can see the run and send a follow-up.",
        ],
        "lessons": [
            (
                "Where a run can start",
                "In the desktop app, choose Cloud in the dropdown under the agent input. On the web, start it from the agents app. On iPhone or iPad, use the Grok Build iOS app. In Slack or Linear, mention @Build. On a GitHub pull request or issue, comment @cursor. On a Bitbucket pull request, comment @build. There is also an API. The GitHub and Slack apps have to be installed by someone who can administer those workspaces. A cloud agent used to be called a Background Agent; the job is the same.",
            ),
            (
                "Write the kickoff like a ticket",
                "The comment is the whole assignment. Include the outcome, the files or screen if you know them, what not to change, and how to test. Ask for a pull request. If the environment cannot run the tests, the agent will still edit code and you will be the first person to find out it fails. Fix the environment or the AGENTS.md note, then run again. Do not paste passwords, tokens, or customer data into the kickoff.",
            ),
            (
                "Steer together",
                "People on the same Grok Build team can open a shared agent and see the conversation, the diff, and the artifacts. They also need their own source-control account connected, plus access to that repository. Team membership alone is not repo access. Follow-up messages are limited by the team's follow-up settings. When a run never starts, check that you are signed in, the provider is connected, you can write to the repo, and the plan includes cloud agents.",
            ),
        ],
        "prompts": [
            "@cursor Fix the empty invoice list so it shows the shared empty state instead of a blank page. Run the test suite. Open a PR and note what you tested.",
        ],
        "practice": [
            "Draft a kickoff comment for a real bug and delete any secret before you send it.",
            "Start it from one surface you do not usually use.",
            "Send one follow-up that narrows the task instead of restarting from zero.",
        ],
        "checklist": [
            "Know the mention for Slack, GitHub, and Bitbucket",
            "Kickoffs include a test",
            "You can open a teammate's run only when you also have repo access",
        ],
    },
    {
        "part": "Part V · Practice",
        "num": 12,
        "title": "Four workflows you can repeat",
        "focus": "Explain, fix, build, and review until the loop is boring.",
        "goals": [
            "Run each workflow once on a real repository.",
            "Choose Plan or Debug on purpose.",
            "Keep a short weekly practice plan.",
        ],
        "lessons": [
            (
                "Explain",
                "Use Ask, or a normal chat where you forbid edits. Ask for entry points, how data moves, and what to read first. Stop when you can draw the path from a user action to the code that handles it. This is the right first workflow in any repo you do not know.",
            ),
            (
                "Fix",
                "Paste the error, the steps, and the expected behavior. Use Agent when the cause is likely visible in the code. Use Debug when you have already guessed twice and been wrong, or when timing is part of the bug. Reproduce the steps the agent gives you so the logs are real. After the fix, run the same steps again and ask it to remove the instrumentation.",
            ),
            (
                "Build, then review",
                "For a feature with a real design choice, start in Plan. Edit the plan until the files and the check are specific, then approve. For a change that is already specified, stay in Agent. When the diff is ready, switch to a review pass: bugs, missing tests, and risk. You can ask for that review in a fresh Ask chat so it does not keep editing. For a feature or a migration that is too big for one thread, create a Project. A coordinator agent plans the work and delegates pieces to other agents. You still review every pull request.",
            ),
        ],
        "prompts": [
            "Explain this codebase. Name the entry points and the path from a user action to the code that handles it. Do not edit files.",
            "Review the current diff for bugs, missing tests, and merge risk. Do not edit files.",
        ],
        "practice": [
            "This week, run Explain on one unfamiliar folder.",
            "Run Fix on one bug you can reproduce.",
            "Run Build on one change you are willing to throw away, then run Review on the diff.",
        ],
        "checklist": [
            "Have finished all four workflows once",
            "Have used Plan or Debug on purpose",
            "Have a weekly slot to repeat one workflow",
        ],
    },
]


SITTINGS = [
    "Sitting 1. Chapters 1–3. Install, map a repo, ship one tiny change.",
    "Sitting 2. Chapters 4–6. Pick modes, rewrite a prompt, restore a checkpoint.",
    "Sitting 3. Chapters 7–8. Add AGENTS.md or one rule, and outline one skill.",
    "Sitting 4. Chapter 9. Do a full task in the grok terminal, including one headless run.",
    "Sitting 5. Chapters 10–11. Confirm the cloud environment, then start one agent from a comment or the web.",
    "Sitting 6. Chapter 12. Repeat Explain, Fix, Build, and Review on a repo you care about.",
]


SHORTCUTS = [
    "Desktop: Cmd+I / Ctrl+I opens the agent.",
    "Desktop: Shift+Tab cycles modes. The mode picker does the same.",
    "Desktop: Cmd+L or Cmd+K (Ctrl+L or Ctrl+K) sends the selection to the agent.",
    "Desktop: type @ to attach a file, folder, or rule.",
    "Desktop: Stop ends the current turn. Restore Checkpoint rolls files back.",
    "Terminal: grok starts a session. grok update updates it. Ctrl+Q quits.",
    "Terminal: Shift+Tab cycles modes. Ctrl+. lists shortcuts. Ctrl+R resumes.",
    "Terminal plan review: a approves, s requests changes, c comments, q quits.",
    "Terminal: /plan enters Plan mode. /view-plan reopens a plan. /usage shows credits.",
    "Headless: grok -p \"your task\". Sign in over SSH with grok login --device-auth.",
    "Cloud from chat: choose Cloud under the agent input.",
    "Slack or Linear: @Build. GitHub: @cursor. Bitbucket: @build.",
]


PROMPT_CARD = [
    (
        "Map a repo",
        "Explain this codebase. Point me to the main entry points, key modules, and anything I should read before making changes.",
    ),
    (
        "Offer options",
        "Suggest three small, safe improvements. Explain the tradeoff of each and wait for me to choose one.",
    ),
    (
        "Fix a bug",
        "When I do <steps>, I get <actual>. Expected: <behavior>. Here is the error: <paste>. Find the cause, fix it, and run <test command>.",
    ),
    (
        "Plan a feature",
        "Add <outcome> in <place>. Constraints: <what must not change>. Plan the approach and wait for approval before editing.",
    ),
    (
        "Review only",
        "Review the current diff for bugs, missing tests, and merge risk. Do not edit files.",
    ),
    (
        "Cloud handoff",
        "Do <outcome>. Match <existing pattern>. Run <tests>. Open a pull request and write what you tested.",
    ),
]


RECOVERY = [
    "It edited the wrong area. Press Stop. Restore the checkpoint. Restate the task with an @ path and a smaller scope.",
    "The plan is plausible but wrong. Do not approve it. Comment on the step that is off, or quit and rewrite the outcome.",
    "The same mistake keeps coming back. Add a short rule or an AGENTS.md note. Do not keep repeating it in chat.",
    "Tests were never run. Ask for the exact command from the README, and read the output before you commit.",
    "A cloud run cannot see a new secret. Secrets load at start. Start a new agent after you add one.",
    "A cloud run never starts. Check sign-in, the source-control connection, write access, and that the plan includes cloud agents.",
    "You are unsure the UI works. Ask for a browser check, or take the cloud desktop and click the flow yourself.",
    "The chat is tangled. Fork from the last good message, or start a new chat with a cleaner task.",
]


def bullets(items, style):
    return ListFlowable(
        [ListItem(Paragraph(rich(item), style), leftIndent=10, bulletColor=GOLD) for item in items],
        bulletType="bullet",
        start="•",
        leftIndent=14,
        spaceAfter=6,
    )


def footer(canvas, doc):
    canvas.saveState()
    if doc.page > 1:
        canvas.setFillColor(ACCENT)
        canvas.rect(0, letter[1] - 0.38 * inch, letter[0], 0.38 * inch, fill=1, stroke=0)
        canvas.setFillColor(white)
        canvas.setFont("Helvetica", 8)
        canvas.drawString(0.7 * inch, letter[1] - 0.24 * inch, "Grok Build Textbook Manual")
        canvas.drawRightString(letter[0] - 0.7 * inch, letter[1] - 0.24 * inch, "Practical course")
        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica", 8)
        canvas.drawCentredString(letter[0] / 2, 0.38 * inch, str(doc.page))
    canvas.restoreState()


def build_pdf():
    s = styles()
    doc = BaseDocTemplate(
        str(OUT),
        pagesize=letter,
        leftMargin=0.72 * inch,
        rightMargin=0.72 * inch,
        topMargin=0.72 * inch,
        bottomMargin=0.65 * inch,
        title="Grok Build Textbook Manual",
        author="Grok Build Textbook Manual",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="main", frames=frame, onPage=footer)])

    story = []
    story.append(Spacer(1, 1.35 * inch))
    story.append(Paragraph("PRACTICAL COURSE", s["brand"]))
    story.append(Paragraph("Grok Build Textbook Manual", s["title"]))
    story.append(Paragraph(
        "How to use the desktop app, the grok terminal, and cloud agents.",
        s["sub"],
    ))
    story.append(Spacer(1, 0.15 * inch))
    story.append(HRFlowable(width="32%", thickness=2, color=GOLD, hAlign="CENTER"))
    story.append(Spacer(1, 0.22 * inch))
    story.append(Paragraph("Twelve short chapters. Practice after each one.", s["sub"]))
    story.append(Paragraph("An original teaching manual, not an official product document.", s["sub"]))
    story.append(PageBreak())

    story.append(Paragraph("How to use this manual", s["h1"]))
    story.append(Paragraph(
        "This book teaches Grok Build as a working habit. Each chapter has a focus, "
        "goals, lessons, prompts you can paste, practice, and an exit checklist. "
        "Do the practice before you move on. Reading alone will not make the shortcuts stick.",
        s["body"],
    ))
    story.append(Paragraph(
        "The product changes. When a key or a screen does not match this book, the "
        f"current description is the official docs at {DOCS}. This manual is original "
        "teaching material. It is not published by xAI.",
        s["body"],
    ))
    story.append(Paragraph("Six sittings", s["h2"]))
    story.append(bullets(SITTINGS, s["bullet"]))
    story.append(Paragraph(
        "Bring a repository you are allowed to change. A personal project is enough. "
        "Use a scratch branch so a bad edit is easy to throw away.",
        s["note"],
    ))
    story.append(PageBreak())

    story.append(Paragraph("Contents", s["h1"]))
    current_part = None
    for chapter in CHAPTERS:
        if chapter["part"] != current_part:
            current_part = chapter["part"]
            story.append(Paragraph(current_part, s["toc_part"]))
        story.append(Paragraph(
            f"<b>{chapter['num']:02d}</b>  {rich(chapter['title'])}",
            s["toc"],
        ))
        story.append(Paragraph(chapter["focus"], s["note"]))
    story.append(Spacer(1, 0.1 * inch))
    story.append(Paragraph("Appendix  Shortcuts, prompt card, and recovery", s["toc"]))
    story.append(PageBreak())

    for chapter in CHAPTERS:
        story.append(Paragraph(chapter["part"], s["part"]))
        story.append(Paragraph(f"Chapter {chapter['num']}. {chapter['title']}", s["h1"]))
        story.append(Paragraph(chapter["focus"], s["note"]))
        story.append(HRFlowable(width="100%", thickness=0.6, color=RULE, spaceBefore=1, spaceAfter=8))
        story.append(Paragraph("Goals", s["label"]))
        story.append(bullets(chapter["goals"], s["bullet"]))
        for title, body in chapter["lessons"]:
            story.append(Paragraph(title, s["h2"]))
            story.append(Paragraph(rich(body), s["body"]))
        if chapter["prompts"]:
            story.append(Paragraph("Prompts to paste", s["label"]))
            for prompt in chapter["prompts"]:
                story.append(Paragraph(rich(prompt), s["prompt"]))
        story.append(Paragraph("Practice", s["label"]))
        story.append(bullets(chapter["practice"], s["bullet"]))
        story.append(Paragraph("Exit checklist", s["label"]))
        story.append(bullets(chapter["checklist"], s["bullet"]))
        story.append(PageBreak())

    story.append(Paragraph("Appendix", s["part"]))
    story.append(Paragraph("Shortcuts, prompts, and recovery", s["h1"]))
    story.append(Paragraph(
        "Keep this page next to the keyboard. Keys are the ones documented for the "
        "Agents Window and the terminal UI. If a build of the app relabels a key, "
        "trust the shortcut list in the product.",
        s["body"],
    ))
    story.append(Paragraph("Shortcut card", s["h2"]))
    story.append(bullets(SHORTCUTS, s["bullet"]))
    story.append(Paragraph("Prompt card", s["h2"]))
    for label, prompt in PROMPT_CARD:
        story.append(Paragraph(label, s["label"]))
        story.append(Paragraph(rich(prompt), s["prompt"]))
    story.append(Paragraph("When it goes wrong", s["h2"]))
    story.append(bullets(RECOVERY, s["bullet"]))
    story.append(Spacer(1, 0.2 * inch))
    story.append(HRFlowable(width="100%", thickness=0.6, color=RULE))
    story.append(Spacer(1, 0.12 * inch))
    story.append(Paragraph("End of the textbook manual", s["sub"]))
    story.append(Paragraph(f"Official docs: {DOCS}", s["sub"]))

    doc.build(story)
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes, {doc.page} pages)")
    return doc.page


def render_html() -> str:
    def e(text: str) -> str:
        return html.escape(text)

    toc_parts = []
    current = None
    links = []
    for chapter in CHAPTERS:
        if chapter["part"] != current:
            if links:
                toc_parts.append(
                    f"<p class='toc-part'>{e(current)}</p>" + "".join(links)
                )
            current = chapter["part"]
            links = []
        links.append(
            f"<a href='#chapter-{chapter['num']}'>"
            f"<span>{chapter['num']:02d}</span> {e(chapter['title'])}</a>"
        )
    if links:
        toc_parts.append(f"<p class='toc-part'>{e(current)}</p>" + "".join(links))
    toc_parts.append(
        "<a href='#appendix'><span>A</span> Shortcuts, prompts, and recovery</a>"
    )

    sittings = "".join(f"<li>{e(item)}</li>" for item in SITTINGS)
    sections = []
    for chapter in CHAPTERS:
        lessons = []
        for title, body in chapter["lessons"]:
            lessons.append(f"<h3>{e(title)}</h3><p>{e(body)}</p>")
        prompts = ""
        if chapter["prompts"]:
            blocks = "".join(f"<pre>{e(p)}</pre>" for p in chapter["prompts"])
            prompts = f"<h3>Prompts to paste</h3>{blocks}"
        goals = "".join(f"<li>{e(g)}</li>" for g in chapter["goals"])
        practice = "".join(f"<li>{e(p)}</li>" for p in chapter["practice"])
        checks = "".join(f"<li>{e(c)}</li>" for c in chapter["checklist"])
        sections.append(
            f"""
<section class="chapter" id="chapter-{chapter['num']}">
  <p class="eyebrow">{e(chapter['part'])}</p>
  <h2><span>Chapter {chapter['num']}</span> {e(chapter['title'])}</h2>
  <p class="focus">{e(chapter['focus'])}</p>
  <h3>Goals</h3>
  <ul>{goals}</ul>
  {''.join(lessons)}
  {prompts}
  <h3>Practice</h3>
  <ol>{practice}</ol>
  <h3>Exit checklist</h3>
  <ul class="checks">{checks}</ul>
</section>"""
        )

    shortcuts = "".join(f"<li>{e(item)}</li>" for item in SHORTCUTS)
    cards = "".join(
        f"<h3>{e(label)}</h3><pre>{e(prompt)}</pre>" for label, prompt in PROMPT_CARD
    )
    recovery = "".join(f"<li>{e(item)}</li>" for item in RECOVERY)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Grok Build Textbook Manual</title>
<style>
  :root {{
    --ink: #1c1917;
    --muted: #57534e;
    --accent: #1e3a5f;
    --gold: #9a3412;
    --bg: #f6f3ee;
    --card: #fffdf9;
    --rule: #e7e0d6;
  }}
  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{
    margin: 0;
    font-family: "Iowan Old Style", Palatino, "Palatino Linotype", Georgia, serif;
    color: var(--ink);
    background:
      radial-gradient(900px 420px at 0% -10%, #efe4d4 0%, transparent 60%),
      radial-gradient(800px 480px at 100% 0%, #e4ebf2 0%, transparent 55%),
      var(--bg);
    line-height: 1.55;
  }}
  .hero {{
    background: linear-gradient(165deg, #14283f 0%, #1e3a5f 58%, #3f2a22 100%);
    color: #f8f4ee;
    padding: 4.2rem 1.25rem 3.2rem;
  }}
  .wrap {{ max-width: 740px; margin: 0 auto; }}
  .brand {{
    font-family: ui-sans-serif, system-ui, sans-serif;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: #fdba74;
    font-size: 0.78rem;
    margin: 0 0 0.9rem;
  }}
  h1 {{
    font-size: clamp(2.3rem, 6vw, 3.5rem);
    line-height: 1.05;
    margin: 0 0 0.8rem;
  }}
  .hero p {{ color: #e7e5e4; max-width: 38rem; margin: 0 0 1.4rem; }}
  .cta {{ display: flex; flex-wrap: wrap; gap: 0.7rem; }}
  .btn {{
    font-family: ui-sans-serif, system-ui, sans-serif;
    text-decoration: none;
    border-radius: 8px;
    padding: 0.7rem 1rem;
    font-weight: 650;
    font-size: 0.95rem;
  }}
  .btn-primary {{ background: #fdba74; color: #1c1917; }}
  .btn-ghost {{ color: #f8f4ee; border: 1px solid #7c93ad; }}
  main {{ padding: 2rem 1.25rem 4rem; }}
  .card {{
    background: var(--card);
    border: 1px solid var(--rule);
    border-radius: 14px;
    padding: 1.2rem 1.25rem 0.6rem;
    margin-bottom: 1.5rem;
  }}
  .toc a {{
    display: flex;
    gap: 0.7rem;
    text-decoration: none;
    color: var(--ink);
    font-family: ui-sans-serif, system-ui, sans-serif;
    font-size: 0.95rem;
    padding: 0.35rem 0;
  }}
  .toc a span {{
    color: var(--gold);
    font-variant-numeric: tabular-nums;
    min-width: 1.6rem;
  }}
  .toc-part {{
    font-family: ui-sans-serif, system-ui, sans-serif;
    color: var(--gold);
    font-size: 0.78rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin: 1rem 0 0.2rem;
  }}
  .chapter {{
    background: var(--card);
    border: 1px solid var(--rule);
    border-radius: 14px;
    padding: 1.3rem 1.25rem 0.4rem;
    margin: 0 0 1rem;
  }}
  .eyebrow {{
    font-family: ui-sans-serif, system-ui, sans-serif;
    color: var(--gold);
    font-size: 0.78rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin: 0;
  }}
  h2 {{ font-size: 1.7rem; line-height: 1.2; margin: 0.2rem 0 0.4rem; }}
  h2 span {{ display: block; font-size: 0.85rem; color: var(--muted); font-weight: 600; }}
  h3 {{
    font-family: ui-sans-serif, system-ui, sans-serif;
    font-size: 1rem;
    margin: 1.1rem 0 0.35rem;
  }}
  .focus {{ color: var(--muted); margin-top: 0; }}
  pre {{
    background: #f5f5f4;
    border-radius: 8px;
    padding: 0.8rem 0.9rem;
    white-space: pre-wrap;
    font-size: 0.86rem;
    line-height: 1.45;
  }}
  .checks li {{ list-style: square; }}
  footer {{
    max-width: 740px;
    margin: 0 auto;
    padding: 0 1.25rem 3rem;
    color: var(--muted);
    font-size: 0.92rem;
  }}
  a {{ color: var(--accent); }}
</style>
</head>
<body>
<header class="hero">
  <div class="wrap">
    <p class="brand">Practical course</p>
    <h1>Grok Build Textbook Manual</h1>
    <p>Twelve chapters on the desktop app, the grok terminal, and cloud agents. Read a chapter, then do the practice.</p>
    <div class="cta">
      <a class="btn btn-primary" href="#contents">Start reading</a>
      <a class="btn btn-ghost" href="pdf/Grok_Build_Textbook_Manual.pdf">Download the PDF</a>
    </div>
  </div>
</header>
<main>
  <div class="wrap">
    <section class="card" id="how-to-use">
      <h2>How to use this manual</h2>
      <p>Each chapter has goals, lessons, prompts you can paste, practice, and an exit checklist. Do the practice on a repository you are allowed to change. Use a scratch branch.</p>
      <p>This is an original teaching manual, not an official xAI document. When a screen does not match, follow the <a href="{DOCS}">Grok Build docs</a>.</p>
      <h3>Six sittings</h3>
      <ol>{sittings}</ol>
    </section>
    <nav class="card toc" id="contents">
      <h2>Contents</h2>
      {''.join(toc_parts)}
    </nav>
    {''.join(sections)}
    <section class="chapter" id="appendix">
      <p class="eyebrow">Appendix</p>
      <h2>Shortcuts, prompts, and recovery</h2>
      <h3>Shortcut card</h3>
      <ul>{shortcuts}</ul>
      <h3>Prompt card</h3>
      {cards}
      <h3>When it goes wrong</h3>
      <ul>{recovery}</ul>
    </section>
  </div>
</main>
<footer>
  <p>End of the textbook manual. Official docs: <a href="{DOCS}">{DOCS}</a></p>
</footer>
</body>
</html>
"""


def build_html():
    WEB.mkdir(parents=True, exist_ok=True)
    (WEB / "pdf").mkdir(exist_ok=True)
    page = WEB / "index.html"
    page.write_text(render_html(), encoding="utf-8")
    shutil.copy(OUT, WEB / "pdf" / OUT.name)
    print(f"Wrote {page}")


def main():
    pages = build_pdf()
    build_html()
    ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(OUT, ARTIFACT)
    if pages < 12:
        raise SystemExit(f"PDF looks too short ({pages} pages)")


if __name__ == "__main__":
    main()
