# Content for: Mastering Cursor AI — Beginner to Master
# Original instructional material for adult beginners.

BOOK = {
    "title": "Mastering Cursor AI",
    "subtitle": "Absolute Beginner to Master",
    "tagline": "A practical field manual for using this AI to learn, build, and get real work done",
}

INTRO = [
    (
        "Who this book is for",
        "This manual is for absolute beginners — including adults starting fresh with AI tools. "
        "You do not need to be a programmer. You need curiosity, patience, and willingness to practice. "
        "If you can send a text message, you can learn this. The goal is not to memorize buzzwords. "
        "The goal is to become skilled at directing the AI so it helps you think, learn, build, and fix things.",
    ),
    (
        "What “mastery” means here",
        "After this book, mastery means you can: explain what the AI is and is not; write clear requests; "
        "run a project from idea to finished file; use GitHub with the AI without panic; catch mistakes; "
        "protect private information; and build your own study systems. Mastery is judgment plus practice, "
        "not typing fancy prompts.",
    ),
    (
        "How to use this book",
        "Read one part at a time. Do every drill. Keep a practice notebook (paper or a GitHub repo). "
        "When a chapter says “Try this,” actually open Cursor and try it. Reading alone will not make you fluent. "
        "Plan on several weeks if you practice a few hours per week; faster if you practice daily.",
    ),
]

PARTS = [
    {
        "part": "Part I",
        "title": "Orientation — What this AI actually is",
        "chapters": [
            {
                "num": 1,
                "title": "The big picture in plain English",
                "sections": [
                    (
                        "A helpful worker that lives in your project",
                        "Think of this AI as a very fast assistant that can read files in your workspace, write new files, "
                        "run commands, talk to connected tools (like GitHub or Google Drive), and explain what it did. "
                        "You give instructions in normal language. It proposes actions and produces results. "
                        "You stay in charge: you decide what “done” means, what is private, and what gets accepted.",
                    ),
                    (
                        "Chat is the steering wheel",
                        "Your messages are the steering wheel. Short vague messages create vague results. "
                        "Clear goals create clearer results. You do not need perfect grammar. You do need a clear outcome: "
                        "what you want, who it is for, and how you will open/use the finished thing.",
                    ),
                    (
                        "It can be wrong",
                        "The AI can misunderstand, invent details, or solve the wrong problem (you already saw that happen "
                        "earlier in this project). That is normal. Master users verify important facts, open the files it made, "
                        "and correct course with a calm follow-up: “Wrong target. I needed X, not Y.”",
                    ),
                    (
                        "Cloud agent vs everyday chat",
                        "In Cursor Cloud / Grok Build style setups, an agent can work in a remote computer environment: "
                        "edit a repo, run builds, open pull requests, upload artifacts. Everyday chat may be lighter. "
                        "Same skill applies to both: clear goals, constraints, and acceptance checks.",
                    ),
                ],
                "drill": [
                    "Write one sentence: “I will use this AI mainly to ___.”",
                    "Write one sentence: “I will not trust it blindly with ___.”",
                    "Tell the AI: “Explain what you can see in my current project in 5 bullets.”",
                ],
                "key_ideas": [
                    "You steer; the AI executes and explains.",
                    "Clarity beats clever wording.",
                    "Verification is part of the skill.",
                ],
            },
            {
                "num": 2,
                "title": "What it can do (the capability map)",
                "sections": [
                    (
                        "Create and edit documents",
                        "Study manuals, READMEs, checklists, lesson plans, resumes drafts, meeting notes templates, "
                        "and long-form guides. It can format Markdown or build PDFs when tools are available.",
                    ),
                    (
                        "Work with code projects",
                        "Create apps, fix bugs, explain errors, add features, write tests, and refactor messy files. "
                        "Even if you are not a developer, you can ask it to build small tools for your learning.",
                    ),
                    (
                        "Use Git and GitHub",
                        "Create branches, commit, push, open pull requests, explain green/red diffs, and help you "
                        "understand merges. This is one of the highest-value skills for modern technical learning.",
                    ),
                    (
                        "Connected tools",
                        "Depending on what you connect: Google Drive uploads, GitHub lookups, web fetch/search, "
                        "publishing small web apps, screen/computer helpers, and more. If a tool is not connected "
                        "(for example OneDrive in an earlier session), the AI should say so instead of pretending.",
                    ),
                    (
                        "Teaching mode",
                        "You can demand beginner explanations, analogies, quizzes, spaced practice plans, and "
                        "“stop and check my understanding” sessions. You already asked for teaching — that is a first-class use.",
                    ),
                ],
                "drill": [
                    "Pick 3 capabilities from this chapter you personally want this month.",
                    "Ask the AI: “Using only my repo, list files and what each is for.”",
                    "Ask: “What tools do you currently have connected?”",
                ],
                "key_ideas": [
                    "Documents, code, GitHub, tools, and teaching are the main pillars.",
                    "Connected tools change what “possible” means today.",
                    "Ask what is connected when unsure.",
                ],
            },
            {
                "num": 3,
                "title": "What it cannot do (and must not do)",
                "sections": [
                    (
                        "It cannot read your mind",
                        "If you say “build a PDF” without saying what topic, it will guess. Guesses can be expensive in time "
                        "and confusion. Always name the subject, audience, and where you want the file delivered.",
                    ),
                    (
                        "It cannot replace your judgment on legal/ethical lines",
                        "Do not ask it to help with crime, unauthorized hacking, scams, or anything that harms people. "
                        "For cybersecurity study, keep a bright line: lab/practice on systems you own or have permission to test.",
                    ),
                    (
                        "It cannot magically access every account",
                        "No OneDrive link? Then OneDrive is not connected. No GitHub login on a machine? Then pushes fail. "
                        "Masters check access instead of assuming.",
                    ),
                    (
                        "It should not hold your secrets",
                        "Never paste passwords, private keys, bank codes, or personal ID numbers into chat. "
                        "Use proper secret storage. If you paste a secret by accident, rotate it.",
                    ),
                ],
                "drill": [
                    "Write your personal “never paste into AI” list.",
                    "Rewrite a vague request into a specific one (topic + audience + delivery).",
                    "Ask the AI what it cannot do in your current setup.",
                ],
                "key_ideas": [
                    "Specificity prevents wrong projects.",
                    "Permission and ethics stay with you.",
                    "Secrets never belong in chat.",
                ],
            },
        ],
    },
    {
        "part": "Part II",
        "title": "Talking to the AI — prompts that work",
        "chapters": [
            {
                "num": 4,
                "title": "The five-part request formula",
                "sections": [
                    (
                        "The formula",
                        "Most strong requests include: (1) Goal — what finished looks like; (2) Audience — who it is for; "
                        "(3) Constraints — length, tone, tools, deadline style; (4) Inputs — files, links, facts to use; "
                        "(5) Delivery — PDF, Drive link, GitHub PR, explanation only.",
                    ),
                    (
                        "Weak vs strong example",
                        "Weak: “Help me with GitHub.” Strong: “I am 41 and a beginner. Teach me pull requests in plain English "
                        "with one analogy and one practice checklist. No jargon without definitions.” "
                        "Weak: “Build a PDF.” Strong: “Build a PenTest+ PT0-003 study manual PDF and upload it to Google Drive.”",
                    ),
                    (
                        "Correcting course",
                        "When it goes wrong, do not restart your whole life story. Send a correction packet: "
                        "“Stop. Wrong deliverable. I needed A. Not B. Keep C from before. Deliver D.” "
                        "Calm corrections create masters faster than anger or silence.",
                    ),
                ],
                "drill": [
                    "Write 3 strong requests using the five-part formula.",
                    "Take one weak request from your history and rewrite it.",
                    "Practice a correction packet on purpose in a small task.",
                ],
                "key_ideas": [
                    "Goal, audience, constraints, inputs, delivery.",
                    "Corrections are normal professional skill.",
                    "Examples beat abstractions.",
                ],
            },
            {
                "num": 5,
                "title": "Modes of asking: teach, do, review, plan",
                "sections": [
                    (
                        "Teach mode",
                        "“Explain like I’m new. Define every term. Quiz me at the end.” Use this for GitHub, cybersecurity, "
                        "and AI itself. Ask for analogies and short checkups.",
                    ),
                    (
                        "Do mode",
                        "“Create the file / fix the bug / upload to Drive.” Use when you want production output. "
                        "Specify acceptance checks: “Done means I can open a Drive link to a PDF.”",
                    ),
                    (
                        "Review mode",
                        "“Read what you made. Find weaknesses. Improve section 2.” Use after any big deliverable.",
                    ),
                    (
                        "Plan mode",
                        "“Do not build yet. Give a 2-week plan with daily tasks.” Use when overwhelmed. "
                        "Planning first prevents another wrong 20-page detour.",
                    ),
                ],
                "drill": [
                    "Label 5 of your real goals as teach/do/review/plan.",
                    "Run one teach-mode session on pull requests.",
                    "Run one plan-mode session for your next 14 days of learning.",
                ],
                "key_ideas": [
                    "Choose a mode before you type.",
                    "Do-mode needs acceptance checks.",
                    "Plan-mode saves wasted builds.",
                ],
            },
            {
                "num": 6,
                "title": "Beginner conversation patterns that save hours",
                "sections": [
                    (
                        "The mirror ask",
                        "“Repeat my goal in your own words before doing anything.” This catches misunderstandings early.",
                    ),
                    (
                        "The scope lock",
                        "“Only do X. Do not redesign Y. Do not add extra features.” Scope lock is how adults keep projects sane.",
                    ),
                    (
                        "The show-your-work ask",
                        "“Tell me what you did, why, and where the file is — in plain English.” You already needed this; keep requiring it.",
                    ),
                    (
                        "The one-link delivery",
                        "“When finished, give me one link or one file path to open. No tool soup.” Especially useful on mobile.",
                    ),
                ],
                "drill": [
                    "Add these four patterns to a note you reuse.",
                    "Use mirror ask on your next non-trivial request.",
                    "Demand one-link delivery on your next file task.",
                ],
                "key_ideas": [
                    "Mirror, lock, show-work, one-link.",
                    "Process prompts are as important as topic prompts.",
                    "Reduce confusion on purpose.",
                ],
            },
        ],
    },
    {
        "part": "Part III",
        "title": "Working with projects, files, and results",
        "chapters": [
            {
                "num": 7,
                "title": "Your workspace is the AI’s desk",
                "sections": [
                    (
                        "What a workspace is",
                        "The workspace is the project folder the agent can see: files, git history, sometimes terminals. "
                        "If your study manuals live there, the AI can update them. If something is only on your phone Notes app, "
                        "the AI cannot see it unless you paste it or upload it.",
                    ),
                    (
                        "Reading before writing",
                        "Good operators often say: “First inspect the repo. Then propose a plan. Wait for my yes.” "
                        "That is slower for tiny tasks, perfect for big ones.",
                    ),
                    (
                        "Artifacts and downloads",
                        "Finished PDFs may appear in the repo, in an artifacts folder, or in Google Drive if uploaded. "
                        "Always ask: “Where do I open it?” until that becomes automatic in the AI’s replies.",
                    ),
                ],
                "drill": [
                    "Ask for a tree of your project in plain language.",
                    "Find where your study PDFs currently live.",
                    "Decide your preferred delivery: Drive link first.",
                ],
                "key_ideas": [
                    "Workspace visibility limits what the AI knows.",
                    "Inspect → plan → build is a pro sequence.",
                    "Always know the open path/link.",
                ],
            },
            {
                "num": 8,
                "title": "Documents, PDFs, and study systems",
                "sections": [
                    (
                        "Why manuals work well with AI",
                        "You can generate structured curricula quickly, then improve them week by week. "
                        "Your GitHub beginner manual and PenTest+ manual are examples of this pattern.",
                    ),
                    (
                        "Quality bar for study PDFs",
                        "Good study PDFs have: clear audience, chapter goals, short explanations, drills, and checklists. "
                        "Bad ones are walls of text with no practice. Always ask for drills.",
                    ),
                    (
                        "Iteration beats one-shot perfection",
                        "Version 1 gets you moving. Version 2 fixes confusion. Version 3 matches your real study pace. "
                        "Say: “Keep the structure. Simplify chapter 4. Add a weekly schedule.”",
                    ),
                ],
                "drill": [
                    "Ask the AI to improve one chapter of an existing manual.",
                    "Request a 7-day study schedule based on your manuals.",
                    "Create a ‘definitions’ glossary for terms that confused you.",
                ],
                "key_ideas": [
                    "Curriculum + drills + iteration.",
                    "Your manuals are living documents.",
                    "Ask for schedules, not only chapters.",
                ],
            },
            {
                "num": 9,
                "title": "When the AI builds the wrong thing",
                "sections": [
                    (
                        "A real lesson from this project",
                        "You asked for a penetration-testing study manual. The agent briefly followed an unrelated repo title "
                        "and built a GitHub-on-iPhone textbook. That was a process failure: it optimized for the repo name "
                        "instead of your stated goal. Your correction taught the right rule: user intent beats folder labels.",
                    ),
                    (
                        "Prevention checklist",
                        "State the subject in the first sentence. State what not to do. Require a mirror summary. "
                        "Require delivery location. If it starts coding a different product, interrupt immediately.",
                    ),
                    (
                        "Recovery checklist",
                        "Say what was wrong. Say what to keep. Say the new deliverable. Ask it to ignore the wrong branch/files "
                        "unless you need them deleted. Then verify the new link/file.",
                    ),
                ],
                "drill": [
                    "Write your personal prevention checklist on paper.",
                    "Role-play a wrong-build correction message.",
                    "Ask the AI to list mistaken assumptions it made in this project history.",
                ],
                "key_ideas": [
                    "Intent > repo name.",
                    "Interrupt early.",
                    "Recover with keep/change/deliver instructions.",
                ],
            },
        ],
    },
    {
        "part": "Part IV",
        "title": "GitHub with AI — from fear to fluency",
        "chapters": [
            {
                "num": 10,
                "title": "Repos, commits, branches, PRs — with AI as coach",
                "sections": [
                    (
                        "Use AI as a narrator",
                        "After any git action, ask: “Explain what just happened like I’m new.” "
                        "You already practiced this with pull requests and green/red numbers. Keep going.",
                    ),
                    (
                        "Let AI do mechanics while you learn meaning",
                        "Early on, it is OK if the agent creates branches and PRs while you learn the vocabulary. "
                        "Your job is to understand the story: side copy → propose → review → merge.",
                    ),
                    (
                        "Green and red numbers",
                        "Green usually means lines added. Red means lines removed. On checks, green check means passed, "
                        "red X means failed. Ask every time you see a new symbol until it sticks.",
                    ),
                ],
                "drill": [
                    "Open your merged PR and ask the AI to walk you through each page section.",
                    "Define branch, commit, PR, merge in your own words; ask AI to grade your definitions.",
                    "Find one green/red diff and explain it out loud.",
                ],
                "key_ideas": [
                    "Mechanics can be assisted; meaning must be yours.",
                    "Narrate every new GitHub screen.",
                    "Symbols deserve definitions.",
                ],
            },
            {
                "num": 11,
                "title": "A safe beginner GitHub workflow with the agent",
                "sections": [
                    (
                        "Recommended beginner loop",
                        "1) State the change. 2) Agent implements on a branch. 3) Agent opens PR. 4) You read the summary. "
                        "5) You merge only if you recognize the change. 6) You ask for a plain-English recap.",
                    ),
                    (
                        "Never merge mystery",
                        "If you do not understand what a PR contains, ask before merging. Merging is a trust action. "
                        "You already merged a real PR — that is genuine progress. Keep understanding ahead of speed.",
                    ),
                    (
                        "Private vs public",
                        "Study notes with no secrets can be public. Credentials, API keys, customer data, and private journals "
                        "must stay private. Ask the AI to scan for secrets before you push if unsure.",
                    ),
                ],
                "drill": [
                    "Write your merge rule: “I only merge when I can finish this sentence: This PR adds ___.”",
                    "Ask for a secrets checklist for beginners.",
                    "Create a tiny docs-only PR on purpose for practice.",
                ],
                "key_ideas": [
                    "Understand before merge.",
                    "Branch + PR is safer than editing main blindly.",
                    "Private data stays private.",
                ],
            },
        ],
    },
    {
        "part": "Part V",
        "title": "Power uses — learning, building, and professional habits",
        "chapters": [
            {
                "num": 12,
                "title": "Using AI as a personal tutor",
                "sections": [
                    (
                        "The tutor contract",
                        "Tell it: “You are my tutor. I am a beginner. Check understanding every 10 minutes of material. "
                        "If I am wrong, correct me kindly and give another question.”",
                    ),
                    (
                        "Spaced practice",
                        "Ask for quizzes on yesterday’s topic before new material. Mastery is retrieval practice, not rereading.",
                    ),
                    (
                        "Dual-track learning",
                        "You can learn GitHub and PenTest+ in parallel: GitHub skills store and organize cybersecurity notes. "
                        "Ask the AI to build combined weekly plans that respect your energy.",
                    ),
                ],
                "drill": [
                    "Run a 15-minute tutor session on pull requests with a quiz.",
                    "Ask for a spaced-repetition schedule for 20 GitHub terms.",
                    "Request a dual-track week plan: GitHub + PenTest+.",
                ],
                "key_ideas": [
                    "Tutor contract shapes behavior.",
                    "Quizzes create memory.",
                    "Parallel tracks need calendars.",
                ],
            },
            {
                "num": 13,
                "title": "Building software and tools without being ‘a developer’",
                "sections": [
                    (
                        "Start with outcomes, not frameworks",
                        "“I need a checklist web page for Week 1–4 GitHub tasks” is better than “Build a React app.” "
                        "Let the AI choose a simple stack unless you have a reason not to.",
                    ),
                    (
                        "Accept small ships",
                        "A working one-page tool beats a broken mega-app. Say: “Smallest useful version first.”",
                    ),
                    (
                        "Read the explanation even if you did not write the code",
                        "Ask: “Explain each file’s job in one sentence.” Owners understand their tools even when AI typed them.",
                    ),
                ],
                "drill": [
                    "Commission a tiny study-checklist page.",
                    "Ask for a file-by-file explanation.",
                    "Request one improvement only — practice scope lock.",
                ],
                "key_ideas": [
                    "Outcomes over tech fashion.",
                    "Ship small.",
                    "Own the explanation.",
                ],
            },
            {
                "num": 14,
                "title": "Research, summaries, and decision support",
                "sections": [
                    (
                        "Good research asks",
                        "“Compare A vs B for a beginner, with risks and a recommendation.” "
                        "“Summarize this error log and likely fixes.” “Turn these notes into an action list.”",
                    ),
                    (
                        "Trust but verify",
                        "For important decisions (money, legal, medical, security), AI is a drafting partner — not the final authority. "
                        "Verify with primary sources and qualified humans when stakes are high.",
                    ),
                    (
                        "Citation habit",
                        "Ask it to separate known facts, inferences, and unknowns. That single habit prevents overconfidence.",
                    ),
                ],
                "drill": [
                    "Ask for a facts/inferences/unknowns breakdown on any topic you care about.",
                    "Have it critique its own answer.",
                    "Practice verifying one claim via an official docs page.",
                ],
                "key_ideas": [
                    "Decision support ≠ automatic authority.",
                    "Separate facts from guesses.",
                    "High stakes need human verification.",
                ],
            },
        ],
    },
    {
        "part": "Part VI",
        "title": "Safety, professionalism, and advanced mastery",
        "chapters": [
            {
                "num": 15,
                "title": "Safety rules you should memorize",
                "sections": [
                    (
                        "The hard no list",
                        "No help with crimes. No unauthorized access. No scams. No child sexual content. "
                        "No pasting secrets. No asking the AI to hide unsafe behavior as a ‘story’ to bypass rules.",
                    ),
                    (
                        "Cybersecurity students: special note",
                        "Learning PenTest+ is legitimate. Practicing attacks is only legitimate on authorized labs and ranges. "
                        "Say “authorized lab only” in your prompts when asking about techniques, and focus on concepts, defense, "
                        "and exam study unless you are in a proper lab environment.",
                    ),
                    (
                        "Account hygiene",
                        "Use unique passwords, 2FA, and least-privilege tokens. Treat AI chats as semi-sensitive workspaces.",
                    ),
                ],
                "drill": [
                    "Write your hard-no list in your study repo.",
                    "Enable/verify 2FA on GitHub if not done.",
                    "Ask AI for a beginner secret-handling checklist.",
                ],
                "key_ideas": [
                    "Ethics are non-negotiable.",
                    "Authorization bounds pentest practice.",
                    "2FA and no-secrets are baseline.",
                ],
            },
            {
                "num": 16,
                "title": "Advanced operator skills",
                "sections": [
                    (
                        "Spec-driven work",
                        "Before big builds, write a mini-spec: goal, users, features in/out, delivery, definition of done. "
                        "Paste the spec. Require the AI to follow it.",
                    ),
                    (
                        "Test after every major change",
                        "“Run it / open it / prove it.” For docs, proof is a readable PDF link. For code, proof is a successful run. "
                        "Masters demand evidence.",
                    ),
                    (
                        "Maintain a personal AI playbook",
                        "Keep a file of your best prompts: tutor mode, PR explain mode, study-manual mode, correction packet. "
                        "Reuse them. This becomes your unfair advantage.",
                    ),
                    (
                        "Multi-step projects",
                        "Break work into milestones. Approve each milestone. This prevents sprawling wrong directions.",
                    ),
                ],
                "drill": [
                    "Create ai-playbook.md in your learning repo with 8 reusable prompts.",
                    "Write a mini-spec for one project you want next month.",
                    "Require evidence on your next do-mode task.",
                ],
                "key_ideas": [
                    "Specs, evidence, playbooks, milestones.",
                    "Advanced = process quality.",
                    "Reuse what works.",
                ],
            },
            {
                "num": 17,
                "title": "Troubleshooting the AI itself",
                "sections": [
                    (
                        "It misunderstood",
                        "Mirror ask + correction packet.",
                    ),
                    (
                        "It cannot access a tool",
                        "Ask what is connected. Authenticate the integration. Use an alternative delivery path (Drive vs OneDrive).",
                    ),
                    (
                        "Output is too complex",
                        "“Explain again in short sentences. One idea per line. No jargon.” You can set a permanent preference.",
                    ),
                    (
                        "Output is too shallow",
                        "“Go deeper on section 2. Give examples and a practice drill.”",
                    ),
                    (
                        "You feel lost",
                        "“Pause. Summarize where we are, what’s done, what’s next, and what I should click.” "
                        "This is allowed and recommended.",
                    ),
                ],
                "drill": [
                    "Save these five troubleshooting moves in your playbook.",
                    "Use the ‘I feel lost’ prompt once this week on purpose.",
                    "Set a standing preference: plain English + one delivery link.",
                ],
                "key_ideas": [
                    "Most failures are recoverable with process prompts.",
                    "Simplify on demand.",
                    "Ask for situation reports.",
                ],
            },
        ],
    },
]

CAPSTONE = {
    "title": "Capstone — Prove you can operate at a high level",
    "intro": (
        "Complete these five missions in order. Do them yourself with the AI as partner. "
        "When finished, you are no longer an absolute beginner — you are a competent operator."
    ),
    "missions": [
        (
            "Mission A — Teach mode mastery",
            "Pick a topic you do not know. Run a 45-minute tutor session with quizzes. Save notes to a GitHub repo.",
        ),
        (
            "Mission B — Do mode mastery",
            "Commission a useful PDF or web checklist. Require Drive (or agreed) delivery. Verify by opening it.",
        ),
        (
            "Mission C — GitHub mastery",
            "Make a branch change, open a PR, explain green/red lines, merge only after you can state what it adds.",
        ),
        (
            "Mission D — Correction mastery",
            "Intentionally give a slightly ambiguous request, then practice a clean correction packet when it drifts.",
        ),
        (
            "Mission E — Playbook mastery",
            "Finalize your personal AI playbook with at least 12 prompts and a safety section.",
        ),
    ],
}

GLOSSARY = [
    ("Agent", "An AI session that can take actions in an environment (edit files, run commands, use tools)."),
    ("Artifact", "A finished file produced for you to open (PDF, image, build output)."),
    ("Branch", "A side line of work in Git so you do not break the main copy."),
    ("Commit", "A saved checkpoint in Git history."),
    ("Context", "What the AI can currently see: your messages, files, tool outputs."),
    ("Delivery", "How you receive the result: link, path, PR, explanation."),
    ("Diff", "A view of what changed; green add, red remove."),
    ("Hallucination", "When an AI states something false with confidence. Verify important claims."),
    ("Issue", "A tracked task/discussion on GitHub."),
    ("Markdown", "Simple text format for README and notes."),
    ("Merge", "Accepting a pull request’s changes into the target branch."),
    ("PR / Pull Request", "A proposal to merge a branch after review."),
    ("Prompt", "Your instruction to the AI."),
    ("Repo / Repository", "A project container with files and history."),
    ("Scope", "The boundaries of what should be done — and not done."),
    ("Secret", "Password, token, key — never paste into chat."),
    ("Spec", "A short written definition of what to build before building."),
    ("Workspace", "The project folder/environment the agent can access."),
]

PROMPT_PACK = [
    (
        "Plain-English standing order",
        "Always explain in plain English. Define new terms. End with what I should click/open next. One primary link or path only.",
    ),
    (
        "Mirror before acting",
        "Before doing work, restate my goal, audience, constraints, and delivery in 4 bullets. Wait for my yes if I asked you to wait.",
    ),
    (
        "Tutor mode",
        "Teach me as a complete beginner. Short lessons. One example. Then 3 quiz questions. Grade my answers.",
    ),
    (
        "Study manual mode",
        "Create an original study manual on SUBJECT for AUDIENCE. Chapters, drills, checklist. Deliver as PDF and upload to Google Drive. Give one link.",
    ),
    (
        "PR explain mode",
        "Explain this pull request like I’m new: what changed, why it matters, what green/red means here, and whether it looks safe to merge.",
    ),
    (
        "Correction packet",
        "Stop. Wrong deliverable. I needed GOAL. Not WRONG_THING. Keep KEEP_LIST. Ignore IGNORE_LIST. Deliver DELIVERY.",
    ),
    (
        "Situation report",
        "Pause and report: (1) what is done, (2) what is in progress, (3) what is blocked, (4) what I should do next.",
    ),
    (
        "Secrets check",
        "Scan the planned commit/files for secrets or private data. List risks before pushing.",
    ),
    (
        "Scope lock",
        "Only do X. Do not redesign Y. Do not add extras. If unsure, ask.",
    ),
    (
        "Evidence please",
        "When finished, prove it: open path/link, and a 5-line summary of how to use it.",
    ),
    (
        "Quiz me",
        "Quiz me on the last topic with 5 questions. Do not give answers until I reply.",
    ),
    (
        "Weekly plan",
        "Make a realistic 7-day plan for my goals with daily time estimates and definition of done for each day.",
    ),
]

WEEKLY_PLAN = [
    ("Week 1", "Ch 1–3 + drills. Create learning repo. Write never-paste list."),
    ("Week 2", "Ch 4–6. Build your first prompt playbook with 8 prompts."),
    ("Week 3", "Ch 7–9. Reorganize study files. Practice correction packet."),
    ("Week 4", "Ch 10–11. Do a tiny PR end-to-end and narrate it."),
    ("Week 5", "Ch 12–14. Tutor sessions + one tiny tool build."),
    ("Week 6", "Ch 15–17. Safety hardening + troubleshooting drills."),
    ("Week 7", "Capstone Missions A–B."),
    ("Week 8", "Capstone Missions C–E. Polish playbook. Celebrate with a written ‘how I work with AI’ one-pager."),
]

PRACTICE_LABS = [
    (
        "Lab 1 — Definitions speed round",
        "Ask the AI to quiz you on glossary terms until you score 10/10 two times in a row.",
    ),
    (
        "Lab 2 — Rewrite weak prompts",
        "Collect 10 weak prompts (from memory or imagination). Rewrite each with the five-part formula.",
    ),
    (
        "Lab 3 — Delivery discipline",
        "For three tasks in a row, require one-link delivery and refuse to accept a reply that buries the link.",
    ),
    (
        "Lab 4 — GitHub narration",
        "After each GitHub action for a week, demand a beginner narration. Save the best explanations in your repo.",
    ),
    (
        "Lab 5 — Wrong-path interrupt",
        "If the AI starts the wrong task, interrupt within one message using a correction packet. Log how quickly you caught it.",
    ),
    (
        "Lab 6 — Dual curriculum",
        "Have the AI build a 4-week combined plan: GitHub skills + PenTest+ Domain 1. Follow it for one week and adjust.",
    ),
    (
        "Lab 7 — Spec then build",
        "Write a 15-line spec for a personal checklist app/page. Build only from the spec. Compare result to spec.",
    ),
    (
        "Lab 8 — Teach-back",
        "Teach pull requests to an imaginary absolute beginner in your own words. Ask AI to critique your teaching.",
    ),
]

FAQ = [
    (
        "Do I need to know how to code?",
        "No. Coding helps for software projects, but many high-value uses are learning, writing, planning, and organizing. "
        "Learn GitHub basics either way.",
    ),
    (
        "What if I feel embarrassed asking basic questions?",
        "Ask them. Beginner questions are how mastery starts. A good operator asks ‘what is this screen?’ early and often.",
    ),
    (
        "How long until I’m good?",
        "With a few hours a week, many adults become comfortably effective in 4–8 weeks. Capstone-level confidence often "
        "lands around 2 months of deliberate practice. ‘Master’ is ongoing judgment, not a finish line.",
    ),
    (
        "Should I use AI to do all my homework/exams?",
        "Use it to learn and practice. For certifications, you must know the material yourself. For school, follow academic rules.",
    ),
    (
        "Why did it ignore my real goal once?",
        "It optimized on the wrong signal (like a repo title). Your job is to lock intent. That skill is part of mastery.",
    ),
    (
        "Can it use OneDrive?",
        "Only if connected. If not, use Google Drive or download/upload manually. Always ask what storage tools are available.",
    ),
    (
        "What is the single best habit?",
        "State the outcome and delivery in every non-trivial request. Then verify by opening the result.",
    ),
]

MASTER_CHECKLIST = [
    "I can explain what the AI is and is not in plain English.",
    "I use goal + audience + constraints + inputs + delivery.",
    "I can switch between teach / do / review / plan modes.",
    "I keep a personal prompt playbook.",
    "I know where my outputs are (Drive/repo/path).",
    "I can correct a wrong direction quickly.",
    "I understand branch, commit, PR, merge, green/red.",
    "I merge only when I can state what changed.",
    "I never paste secrets into chat.",
    "I verify important claims.",
    "I can run a tutor session with quizzes.",
    "I can commission a small tool and understand its files.",
    "I can write a mini-spec before a big build.",
    "I can give a situation-report prompt when lost.",
    "I completed the five capstone missions.",
]
