"""Sixteen-week GitHub + Grok Build course content."""

COURSE_TITLE = "GitHub Mastery: A Four-Month Textbook Course"
COURSE_SUBTITLE = "Basics first. Then GitHub with Grok Build. Reading plus labs every week."

MONTHS = [
    {
        "name": "Month 1 · GitHub foundations",
        "weeks": "Weeks 1–4",
        "aim": "Accounts, repositories, everyday Git, and branches until you can push with confidence.",
    },
    {
        "name": "Month 2 · Collaboration on GitHub",
        "weeks": "Weeks 5–8",
        "aim": "Issues, pull requests, review, and team habits so other people can work with you.",
    },
    {
        "name": "Month 3 · GitHub with Grok Build",
        "weeks": "Weeks 9–12",
        "aim": "Connect Grok Build to your repos, steer agents, review their pull requests, and teach the project with rules.",
    },
    {
        "name": "Month 4 · Real workflows and a capstone",
        "weeks": "Weeks 13–16",
        "aim": "Cloud agents from GitHub, CI that agents can run, multi-file features, and one finished contribution.",
    },
]

WEEKS = [
    {
        "month": "Month 1 · GitHub foundations",
        "num": 1,
        "title": "Your GitHub account and workspace",
        "focus": "Sign up, secure the account, and learn the website layout before you touch Git.",
        "goals": [
            "Create or secure a GitHub account with two-factor authentication.",
            "Install Git on your computer and confirm github.com opens in a browser.",
            "Name the main areas of the GitHub website: Home, Notifications, Your repositories, Settings.",
        ],
        "reading": [
            (
                "What GitHub is",
                "GitHub is a website and a set of tools for storing software projects and working on them with other people. "
                "Under the hood, projects use Git: a history of every saved change. GitHub adds a home page for each "
                "project, discussion tools, review tools, and automation. You do not need to be a professional programmer "
                "to start. You do need an account, a browser, and a willingness to practice small steps every week.",
            ),
            (
                "Account security",
                "Treat your GitHub account like email for your work identity. Use a unique password or a password manager. "
                "Turn on two-factor authentication (2FA) with an authenticator app or a passkey. Avoid SMS if you can. "
                "Add a recovery method so you are not locked out. Never share personal access tokens in chat, screenshots, "
                "or public repositories. If a token leaks, revoke it in Settings immediately.",
            ),
            (
                "The website map",
                "After you sign in, the top bar usually shows search, create (+), notifications (bell), and your avatar. "
                "Your avatar opens Settings, Your repositories, and Your organizations. The Home feed shows activity for "
                "repos you watch or contribute to. Notifications is your inbox for mentions, reviews, and failed checks. "
                "Spend this week clicking around a public repo you care about without changing anything. Orientation beats speed.",
            ),
            (
                "Git versus GitHub",
                "Git runs on your computer (and inside GitHub). It records commits: snapshots with a message. GitHub hosts "
                "remote copies of those histories and adds Issues, Pull Requests, Actions, and more. You can use GitHub "
                "in the browser for many tasks. Larger edits usually need Git on a laptop plus an editor. This course uses both.",
            ),
        ],
        "lab": {
            "title": "Lab 1 · Secure account and map the site",
            "time": "45–60 minutes",
            "prep": [
                "A computer with a browser.",
                "Email address you control.",
                "Optional: phone authenticator app (Google Authenticator, 1Password, Authy, or similar).",
            ],
            "steps": [
                "Go to github.com. Sign in or create an account.",
                "Open Settings → Password and authentication. Enable 2FA. Confirm you can still sign in.",
                "Open Settings → Emails. Confirm your primary email. Decide whether it is public on your profile.",
                "Open your profile. Set a clear display name and a short bio (one sentence is enough).",
                "From the top search box, find a public repository you know (for example facebook/react or microsoft/vscode). Open it.",
                "Without editing, click these tabs if present: Code, Issues, Pull requests, Actions, Security. Write one sentence per tab about what you see.",
                "Open the Notifications page from the bell icon. Note whether the inbox is empty or full.",
                "Install Git if needed. On macOS: xcode-select --install or install from git-scm.com. On Windows: Git for Windows. On Linux: your package manager (apt install git).",
                "In a terminal, run: git --version. Write down the version number.",
            ],
            "done_when": [
                "2FA is on and you can still sign in.",
                "You have notes describing five GitHub tabs on a public repo.",
                "git --version prints a version on your machine.",
            ],
        },
        "checklist": [
            "Account created or recovered",
            "2FA enabled",
            "Profile readable",
            "Git installed and version recorded",
        ],
    },
    {
        "month": "Month 1 · GitHub foundations",
        "num": 2,
        "title": "Repositories: create, read, and document",
        "focus": "A repository is the home for a project. Learn to create one and write a README strangers can follow.",
        "goals": [
            "Create a public practice repository on GitHub.",
            "Explain README, LICENSE, .gitignore, and the default branch.",
            "Clone the repository to your computer and open it in a folder.",
        ],
        "reading": [
            (
                "What a repository holds",
                "A repository (repo) is a project folder with history. On GitHub it also has a web page. The Code tab shows "
                "files. The default branch (usually main) is the accepted current version. Releases mark versions you ship. "
                "Topics and a description help people find the repo. Visibility can be public (anyone can read) or private "
                "(only people you invite). For this course, use a public practice repo unless your workplace forbids it.",
            ),
            (
                "README is the front door",
                "README.md is Markdown: plain text with light formatting. A good README answers: What is this? How do I run it? "
                "How do I contribute? What license applies? Write for a tired stranger. Short paragraphs beat long walls. "
                "Link to docs when they exist. If the project is a learning sandbox, say so in the first paragraph.",
            ),
            (
                "LICENSE and .gitignore",
                "A LICENSE file tells others what they may do with your code. MIT and Apache-2.0 are common for learning projects. "
                "If you skip a license, default copyright rules apply and reuse is unclear. A .gitignore file lists files Git should "
                "not track (secrets, build folders, OS junk). Never commit .env files with passwords. Add them to .gitignore early.",
            ),
            (
                "Clone means copy with history",
                "Cloning downloads the repo and its Git history to your machine. After cloning, you work in that folder, commit "
                "locally, then push to GitHub. HTTPS cloning is simplest for beginners. SSH cloning needs a key pair uploaded "
                "to GitHub. Either works; pick one and stick with it for Month 1.",
            ),
        ],
        "lab": {
            "title": "Lab 2 · Create and clone a practice repo",
            "time": "60–75 minutes",
            "prep": [
                "GitHub account from Week 1.",
                "Terminal and Git working.",
                "A text editor (VS Code, Grok Build desktop, Notepad++, or similar).",
            ],
            "steps": [
                "On github.com click + → New repository.",
                "Name it github-course-practice (or similar). Make it Public. Check Add a README file. Add a .gitignore for your language if offered (Python or Node is fine). Choose MIT License. Create repository.",
                "Edit the README on the website. Add: a one-line purpose, a How to use section with three bullet steps, and a Course note that this repo is for lab practice. Commit the change on main.",
                "Copy the clone URL from the green Code button.",
                "In a terminal, go to a learning folder. Run: git clone <URL>. Then: cd github-course-practice.",
                "Run: ls (or dir on Windows) and git status. Confirm the README is present and the working tree is clean.",
                "Open README.md in your editor. Add a Lab log section with today's date and one sentence. Save.",
                "Run: git add README.md && git status. Confirm only README is staged.",
                "Run: git commit -m \"Add lab log to README\". Then: git push. Refresh the GitHub page and confirm the change appears.",
            ],
            "done_when": [
                "The repo exists on GitHub with README, license, and .gitignore.",
                "A local clone exists and you pushed one commit from your computer.",
                "You can explain clone vs download ZIP in one sentence.",
            ],
        },
        "checklist": [
            "Practice repo created",
            "README rewritten once",
            "Clone + push succeeded",
        ],
    },
    {
        "month": "Month 1 · GitHub foundations",
        "num": 3,
        "title": "Everyday Git: status, add, commit, push, pull",
        "focus": "Build muscle memory for the five commands you will use constantly.",
        "goals": [
            "Use git status to know what changed before you commit.",
            "Write commit messages that say why, not only what.",
            "Pull before you push when working across two places.",
        ],
        "reading": [
            (
                "The working loop",
                "Edit files → git status → git add → git commit → git push. That loop is most of beginner Git. "
                "git status is your map: modified, staged, untracked. Read it every time. git add chooses what enters "
                "the next snapshot. git commit saves the snapshot with a message. git push sends commits to GitHub. "
                "git pull brings new commits from GitHub into your local branch.",
            ),
            (
                "Commit messages",
                "A useful message completes the sentence: If applied, this commit will… Examples: Fix typo in install steps; "
                "Add lab notes for week 3. Avoid messages like update or fix that say nothing. Prefer one logical change "
                "per commit while learning. You can refine style later; clarity beats cleverness.",
            ),
            (
                "Mistakes beginners make",
                "Committing secrets. Fix by rotating the secret and removing it from history if needed—ask for help before "
                "rewriting history on shared branches. Committing huge binary folders. Use .gitignore. Forgetting to pull "
                "after editing on the website, then getting a rejected push. Pull (or pull --rebase if that is your team style), "
                "resolve conflicts carefully, then push. Never force-push to main while learning.",
            ),
            (
                "Seeing history",
                "git log --oneline shows recent commits. On GitHub, the Commits page shows the same history with avatars "
                "and links. Reading history teaches you how a project evolved. When something breaks, history helps you "
                "find when it broke. Practice reading before you need it in a crisis.",
            ),
        ],
        "lab": {
            "title": "Lab 3 · Ten commits of deliberate practice",
            "time": "60 minutes",
            "prep": [
                "Local clone of github-course-practice from Week 2.",
                "Editor open in that folder.",
            ],
            "steps": [
                "Create a folder notes/ and a file notes/week03.md with a heading and three bullet goals for this week.",
                "Run git status. Stage and commit with message: Add week 3 notes skeleton. Push.",
                "Add five short glossary terms to notes/week03.md (repository, commit, branch, remote, pull request). Commit and push.",
                "On github.com, edit notes/week03.md in the browser. Add one line: Edited on the website. Commit.",
                "On your computer, change the same file differently without pulling. Try git push. Read the error.",
                "Run git pull. If Git opens a merge commit or rebases, follow the prompts. Open the file, keep both useful lines, save.",
                "If a merge happened: git add notes/week03.md && git commit (if needed) && git push.",
                "Run git log --oneline -n 10. Paste the output into notes/week03.md under a History sample heading. Commit and push.",
                "Write three sentences in the notes file: what status showed, what the rejected push meant, what pull did.",
            ],
            "done_when": [
                "You have at least five local commits pushed for this lab.",
                "You recovered from a rejected push by pulling.",
                "Your notes explain status, push rejection, and pull in your own words.",
            ],
        },
        "checklist": [
            "Can run status/add/commit/push without notes",
            "Survived a pull after a website edit",
            "Commit messages describe why",
        ],
    },
    {
        "month": "Month 1 · GitHub foundations",
        "num": 4,
        "title": "Branches: safe places to try work",
        "focus": "Keep main stable. Do experiments on a branch, then merge with a pull request next month.",
        "goals": [
            "Create, switch, and delete branches locally and on GitHub.",
            "Explain why main should stay releasable.",
            "Open a comparison view between a branch and main.",
        ],
        "reading": [
            (
                "Why branches exist",
                "A branch is a movable label pointing at a commit. Creating a branch lets you build a change without "
                "disturbing main. Teams protect main so random experiments do not break the default project. Your "
                "practice repo may not need protection rules yet, but the habit still matters: new work gets a new branch.",
            ),
            (
                "Naming branches",
                "Use short, readable names: week04-glossary, fix-readme-typo, feature/notes-index. Include a ticket number "
                "when your team uses them (issue-12-login-copy). Avoid spaces. Avoid branch names that look like passwords.",
            ),
            (
                "Commands to know",
                "git switch -c name creates and switches (older Git uses checkout -b). git switch main returns to main. "
                "git branch lists local branches. git push -u origin name publishes the branch. On GitHub, branches appear "
                "in the branch dropdown on the Code tab. Deleting a merged branch reduces clutter; deleting an unmerged "
                "branch throws away that line of work—be sure first.",
            ),
            (
                "Merge preview",
                "Next month you will open pull requests. This week, use Compare on GitHub to see a diff from your branch "
                "to main. Reading diffs is a career skill. Start with small diffs so the screen is not overwhelming.",
            ),
        ],
        "lab": {
            "title": "Lab 4 · Feature branch and compare view",
            "time": "50–70 minutes",
            "prep": [
                "Clean main branch: git switch main && git pull.",
            ],
            "steps": [
                "Create a branch: git switch -c week04-branching-lab.",
                "Add notes/week04.md describing branches in your own words (half a page).",
                "Commit and push with upstream: git push -u origin week04-branching-lab.",
                "On GitHub, switch the branch dropdown to week04-branching-lab. Confirm the file exists there and not only locally.",
                "Open the Compare link (or /compare/main...week04-branching-lab). Read the diff. Screenshot or note how many files changed.",
                "Switch back to main locally: git switch main. Confirm notes/week04.md is absent on main (until merged later).",
                "Make a tiny commit on main (update Lab log date). Push main.",
                "Switch back to your lab branch. Run git merge main (or rebase if you already use it). Resolve if needed. Push the branch again.",
                "In notes/week04.md on the branch, add: why keeping week04 work off main felt safer. Commit and push.",
            ],
            "done_when": [
                "A named branch exists on GitHub with your week04 notes.",
                "You viewed a compare diff against main.",
                "You can switch between main and the branch locally without fear.",
            ],
        },
        "checklist": [
            "Created and pushed a branch",
            "Compared branch to main on GitHub",
            "Merged or rebased main into the branch once",
        ],
    },
    {
        "month": "Month 2 · Collaboration on GitHub",
        "num": 5,
        "title": "Issues: the work tracker",
        "focus": "Capture bugs and tasks so work does not live only in your head.",
        "goals": [
            "Write a clear bug issue and a clear task issue.",
            "Use labels, assignees, and milestones when available.",
            "Link commits or branches to issues with keywords.",
        ],
        "reading": [
            (
                "Issues are durable notes",
                "An Issue records something to discuss or do: a bug, a feature idea, a chore. Good issues outlive chat "
                "threads. They have a number (#12) you can reference from commits and pull requests. Closing an issue "
                "marks the work done. Reopening is allowed when the fix failed.",
            ),
            (
                "Bug report structure",
                "Title: short failure statement. Body: what you expected, what happened, steps to reproduce, environment "
                "(OS, browser, versions), and screenshots if useful. Separate facts from guesses. One bug per issue when "
                "possible. For tasks, write the outcome that means done.",
            ),
            (
                "Labels and triage",
                "Labels like bug, docs, good first issue help sorting. Assignees show who owns the next action. Milestones "
                "group work toward a date or release. On small personal repos, even two labels (bug, chore) help. Avoid "
                "twenty unused labels.",
            ),
            (
                "Linking work",
                "In a commit or pull request body, phrases like Fixes #12 or Closes #12 can close the issue when the PR "
                "merges (on the default branch). Use Refs #12 when you only want a mention. Linking keeps history searchable.",
            ),
        ],
        "lab": {
            "title": "Lab 5 · Issue tracker for the practice repo",
            "time": "55 minutes",
            "prep": [
                "Practice repo on GitHub.",
                "Issues enabled (default for new repos).",
            ],
            "steps": [
                "Create issue #1 titled: Docs: README missing setup time estimate. Body: expected section, actual gap, done when README lists time.",
                "Create issue #2 titled: Bug: Lab log has no newest-first order. Body: steps, expected, actual (even if minor).",
                "Add labels: create docs and bug if missing, apply them.",
                "Assign issue #1 to yourself.",
                "On a branch week05-issues, edit README to fix issue #1. Commit with message: Clarify setup time in README. Fixes #<number>.",
                "Push the branch. Do not merge yet if you prefer waiting for Week 6 PR lab—or open a small PR and merge if you already know how.",
                "Comment on issue #2 with a proposed approach in three bullets. Do not close it yet.",
                "Star your own practice repo. Enable Watch → Participating or All for this repo only.",
                "Export or copy both issue URLs into notes/week05.md and push that note on a branch or main.",
            ],
            "done_when": [
                "Two quality issues exist with labels.",
                "At least one commit references an issue number.",
                "You can open Issues and find both in under ten seconds.",
            ],
        },
        "checklist": [
            "Wrote a bug issue and a task issue",
            "Used labels and assignee",
            "Referenced an issue from a commit",
        ],
    },
    {
        "month": "Month 2 · Collaboration on GitHub",
        "num": 6,
        "title": "Pull requests: propose, discuss, merge",
        "focus": "A pull request (PR) is how you ask to merge a branch after review.",
        "goals": [
            "Open a PR with a clear summary and test plan.",
            "Respond to review comments without taking them personally.",
            "Merge with a strategy your repo allows (merge commit, squash, or rebase).",
        ],
        "reading": [
            (
                "Anatomy of a PR",
                "A pull request compares a head branch to a base branch (often main). The Conversation tab holds discussion. "
                "Files changed shows the diff. Checks show automated tests if configured. Reviewers approve, comment, or "
                "request changes. Merging applies the work to the base branch. Closing without merge abandons or defers it.",
            ),
            (
                "Writing the description",
                "Template: Why (problem), What (change), How tested, Risks, Screenshots. Link Issues with Fixes #n. "
                "Assume reviewers did not watch you work. Short paragraphs. Bullet the test plan so others can repeat it.",
            ),
            (
                "Merge strategies",
                "Create a merge commit keeps all commits. Squash and merge folds them into one commit on main (tidy history). "
                "Rebase and merge replays commits without a merge commit. Pick what the repo recommends. On your practice "
                "repo, squash is often easiest while learning.",
            ),
            (
                "PR etiquette",
                "Keep PRs small when you can. Respond to every review thread. Mark conversations resolved when fixed. "
                "Do not merge if you do not understand a change—even your own after a long break. Prefer draft PRs for "
                "early feedback before the work is ready.",
            ),
        ],
        "lab": {
            "title": "Lab 6 · Open, review, and merge a PR",
            "time": "70 minutes",
            "prep": [
                "Branch with unfinished work from Week 4 or 5, or create week06-pr-lab from main.",
            ],
            "steps": [
                "Ensure your branch has at least two commits of meaningful notes or docs changes.",
                "Push the branch. On GitHub click Compare & pull request.",
                "Write a full description using Why / What / How tested / Risks. Link an issue if one fits.",
                "Self-review the Files changed tab. Fix anything embarrassing with a follow-up commit and push.",
                "If possible, ask a friend to comment—or leave a review on your own PR noting one improvement, then address it in a new commit.",
                "Merge the PR (squash preferred). Confirm the issue closes if you used Fixes #n.",
                "Locally: git switch main && git pull. Confirm the files arrived.",
                "Delete the remote branch when GitHub offers it. Delete the local branch: git branch -d week06-pr-lab.",
                "Write notes/week06.md: what the PR URL was, which merge button you used, and one thing you would do differently.",
            ],
            "done_when": [
                "A merged PR exists on the practice repo.",
                "Main locally matches GitHub after pull.",
                "The feature branch is cleaned up remotely.",
            ],
        },
        "checklist": [
            "Opened a PR with a real description",
            "Merged to main",
            "Pulled main locally afterward",
        ],
    },
    {
        "month": "Month 2 · Collaboration on GitHub",
        "num": 7,
        "title": "Code review that helps",
        "focus": "Give and receive feedback that improves the change without demoralizing people.",
        "goals": [
            "Leave inline comments on a diff.",
            "Separate blocking issues from optional nits.",
            "Change a PR based on feedback and re-request review.",
        ],
        "reading": [
            (
                "What review is for",
                "Review catches bugs, unclear naming, missing tests, and accidental secrets. It also spreads knowledge. "
                "It is not a dominance contest. Aim for: Could a teammate maintain this? Would I approve shipping this risk?",
            ),
            (
                "How to comment",
                "Point at a line. State the problem, then a suggested direction. Prefer examples. Prefix optional polish "
                "with nit:. Ask questions when unsure. Praise clear work briefly—it teaches what good looks like.",
            ),
            (
                "Receiving review",
                "Assume good intent. If feedback is unclear, ask. If you disagree, explain with evidence. Push fixes as "
                "new commits (easier to re-review) unless the team asks you to amend. Re-request review when ready.",
            ),
            (
                "Reviewing your own PR first",
                "Always read your Files changed tab before inviting humans. You will catch half the issues. This habit "
                "matters even more when an AI agent drafts the PR later in the course.",
            ),
        ],
        "lab": {
            "title": "Lab 7 · Review drill on a docs PR",
            "time": "60 minutes",
            "prep": [
                "Create a branch with intentional small flaws in a Markdown file (typo, unclear sentence, missing step).",
            ],
            "steps": [
                "Open a draft PR titled Review drill: notes improvements.",
                "In Files changed, start a review. Leave at least three inline comments: one blocking, one question, one nit.",
                "Submit the review as Comment (or Request changes if you are simulating a teammate).",
                "Address the blocking item in a new commit. Reply to each thread with Done or a short answer.",
                "Resolve conversations that are finished.",
                "Mark the PR ready and merge after a final self-approve decision written in the Conversation tab.",
                "Find a public PR on an open-source repo. Read the description and one file. Write a private note: would you approve? why?",
                "Add notes/week07.md with a personal definition of blocking vs nit. Commit via PR or direct to main.",
            ],
            "done_when": [
                "You submitted a multi-comment review on a PR.",
                "You fixed feedback with a follow-up commit.",
                "You wrote your blocking vs nit rule.",
            ],
        },
        "checklist": [
            "Inline review comments practiced",
            "Follow-up commit addressed feedback",
            "Personal review bar written down",
        ],
    },
    {
        "month": "Month 2 · Collaboration on GitHub",
        "num": 8,
        "title": "Notifications, organizations, and project hygiene",
        "focus": "Control noise, understand orgs/teams at a basic level, and keep the repo tidy.",
        "goals": [
            "Configure notification settings so the inbox is usable.",
            "Explain owner, collaborator, and organization member at a high level.",
            "Apply basic hygiene: descriptions, topics, archived branches, SECURITY.md or support note.",
        ],
        "reading": [
            (
                "Notifications without burnout",
                "Watching every repository on All Activity will drown you. Prefer Participating and @mentions. Unsubscribe "
                "from noisy threads. Use Done in the inbox. Route emails carefully if you enable them. Mobile and desktop "
                "apps help, but settings matter more than apps.",
            ),
            (
                "People and permissions",
                "On a personal repo, Collaborators receive access you grant. Organizations group many repos and teams with "
                "roles (read, triage, write, maintain, admin). You do not need an org for this course. If you join one at "
                "work, read their CONTRIBUTING and branch protection rules before you push.",
            ),
            (
                "Hygiene checklist",
                "Description and topics filled. README current. License present. Default branch protected when others join. "
                "Stale branches deleted. Secrets scanned. A short SUPPORT or FAQ section reduces repeat questions. "
                "Good hygiene is kindness to future you.",
            ),
            (
                "Month 2 retrospective",
                "By now you can track work with Issues and land changes with PRs. Month 3 adds Grok Build: an agent that "
                "can open those PRs for you. Your review skills become the safety net. Do not skip the labs ahead—the "
                "agent cannot replace your judgment.",
            ),
        ],
        "lab": {
            "title": "Lab 8 · Inbox zero and repo polish",
            "time": "55 minutes",
            "prep": [
                "Practice repo plus any other repos you watch.",
            ],
            "steps": [
                "Open GitHub Settings → Notifications. Disable email for noise you do not need. Keep important security alerts on.",
                "For three watched repos, set Watch to Participating or Unwatch.",
                "Process your Notifications inbox to Done for everything older than seven days (or unsubscribe).",
                "On the practice repo: set Description, add 2–3 Topics, confirm LICENSE exists.",
                "Create a simple SUPPORT.md stating this is a personal learning repo and issues may be slow.",
                "Open the Branches page. Delete any merged leftover branches.",
                "Add a collaborator only if you have a real person to invite—otherwise skip and write how you would invite someone.",
                "Write notes/week08.md: Month 2 retrospective, ten lines. Push via PR.",
            ],
            "done_when": [
                "Notification settings changed deliberately.",
                "Practice repo description, topics, and SUPPORT.md exist.",
                "Merged branches cleaned up.",
            ],
        },
        "checklist": [
            "Inbox under control",
            "Repo metadata polished",
            "Month 2 retrospective written",
        ],
    },
    {
        "month": "Month 3 · GitHub with Grok Build",
        "num": 9,
        "title": "Meet Grok Build as a GitHub teammate",
        "focus": "Understand what Grok Build can do to a repository—and what you must still do yourself.",
        "goals": [
            "Name the difference between local Grok Build and cloud agents.",
            "Connect the idea of branch + PR to agent handoffs.",
            "Write a personal rule for what you will never let an agent merge alone.",
        ],
        "reading": [
            (
                "Grok Build in one page",
                "Grok Build is a coding agent. You describe an outcome; it reads the project, edits files, runs commands, "
                "and shows a diff. On your computer it edits a local checkout. In the cloud it uses a virtual machine, "
                "pushes a branch, and opens a pull request. Either way, you remain the reviewer and the account owner.",
            ),
            (
                "Why GitHub skills come first",
                "If you cannot read a diff or write an issue, an agent accelerates confusion. Months 1–2 gave you the "
                "vocabulary: branch, commit, PR, review, Checks. Month 3 teaches you to assign work to an agent the way "
                "you would assign work to a junior teammate: clear outcome, constraints, and a test.",
            ),
            (
                "Trust boundaries",
                "Agents can run commands and edit many files. They can misunderstand requirements. They can expose secrets "
                "if you paste them into prompts. Never paste passwords, tokens, or private customer data into a prompt. "
                "Never approve a PR you have not read. Keep main protected when others (or agents) can push branches.",
            ),
            (
                "Surfaces you may use",
                "Desktop Agents Window, the grok terminal, the Grok Build web app, iOS app, Slack (@Build), GitHub comments "
                "(@cursor on issues/PRs), Bitbucket (@build), Linear, and an API. This course emphasizes desktop/local "
                "plus cloud agents that open GitHub PRs. Official docs: https://docs.grok.com/build",
            ),
        ],
        "lab": {
            "title": "Lab 9 · Policy before power",
            "time": "45 minutes",
            "prep": [
                "Access to Grok Build on a plan that can edit code (local or cloud).",
                "Practice repo available.",
            ],
            "steps": [
                "Create docs/AGENT_POLICY.md in the practice repo with sections: Allowed tasks, Forbidden tasks, Required tests, Merge rules.",
                "Forbidden examples to include: force-push to main, production secrets, dependency major bumps without asking.",
                "Merge rules: Agent may open PRs; only I merge after reading Files changed.",
                "Commit on a branch and open a PR titled Add agent policy. Merge it yourself after self-review.",
                "In Grok Build (Ask mode or with do not edit), ask: Summarize this repository's purpose from the README. Do not edit files.",
                "Save the summary into notes/week09.md. Correct any mistakes manually.",
                "Write three tasks you would give an agent next week, each with an outcome and a test command or manual check.",
            ],
            "done_when": [
                "AGENT_POLICY.md is on main.",
                "You received a no-edit summary from Grok Build.",
                "Three candidate agent tasks are written.",
            ],
        },
        "checklist": [
            "Can explain local vs cloud agent handoff",
            "Personal merge rule written",
            "Policy file merged",
        ],
    },
    {
        "month": "Month 3 · GitHub with Grok Build",
        "num": 10,
        "title": "Local agent loop: edit, diff, push",
        "focus": "Use Grok Build on your machine against a real clone, then push a branch like a human.",
        "goals": [
            "Open the practice repo in Grok Build and complete a small docs change.",
            "Review the diff before commit.",
            "Push a branch and open a PR yourself (or let the agent draft the PR text).",
        ],
        "reading": [
            (
                "Local loop steps",
                "Open folder → describe task → watch edits → run tests or checks → review diff → commit → push → open PR. "
                "You can ask the agent to write the commit message and PR body, but you click merge only after reading. "
                "If the agent wanders, press Stop, restore a checkpoint if needed, and restate a smaller task.",
            ),
            (
                "Prompt shape for GitHub work",
                "Include: outcome, paths (@README.md), constraints (docs only), and verification (open the preview / run "
                "markdown link check / manual read). Say Do not open a PR if you want to commit yourself. Say Create a "
                "branch named … if you want a specific name.",
            ),
            (
                "Checkpoints vs Git",
                "Checkpoints undo agent file changes inside the chat timeline. Git commits are the durable history you "
                "share with GitHub. Use checkpoints to recover from a bad agent turn. Use Git for anything you want to keep.",
            ),
            (
                "When local is better than cloud",
                "Local is better for private experiments, private secrets already on your laptop (still do not paste them), "
                "and rapid back-and-forth. Cloud is better when you want an isolated VM, parallel agents, or a PR opened "
                "while your laptop sleeps. You will practice cloud soon.",
            ),
        ],
        "lab": {
            "title": "Lab 10 · Agent-assisted docs PR",
            "time": "70 minutes",
            "prep": [
                "Clone practice repo open in Grok Build desktop or terminal (grok).",
                "Clean main pulled.",
            ],
            "steps": [
                "Prompt: Create a branch week10-agent-docs. Add docs/setup.md with install/git clone steps for this repo. Match README tone. Do not edit unrelated files. Wait after the diff for my review.",
                "Review the diff. Request changes if needed (too long, missing clone URL, wrong branch name).",
                "Ask the agent to run any light check you have—or manually read docs/setup.md aloud for gaps.",
                "Commit and push (agent may help). Open a PR with a proper description. Link AGENT_POLICY.md in the PR body as context.",
                "Self-review Files changed. Merge with squash.",
                "In notes/week10.md record: the exact prompt you used, what you corrected, and time spent reviewing vs generating.",
                "Intentionally give a vague prompt once (improve the docs). Stop it quickly. Note why it went wrong.",
            ],
            "done_when": [
                "docs/setup.md merged via PR.",
                "You corrected at least one agent mistake (or documented that the first diff was acceptable and why).",
                "Vague-prompt failure note exists.",
            ],
        },
        "checklist": [
            "Completed local agent → PR loop",
            "Reviewed diff before merge",
            "Captured prompt lessons in notes",
        ],
    },
    {
        "month": "Month 3 · GitHub with Grok Build",
        "num": 11,
        "title": "Reviewing agent pull requests",
        "focus": "Treat agent PRs like junior-dev PRs: assume competence, verify everything.",
        "goals": [
            "Use a repeatable review checklist for agent output.",
            "Catch surprise file changes and dependency edits.",
            "Ask the agent to fix review comments on the same branch.",
        ],
        "reading": [
            (
                "Agent failure modes",
                "Common issues: editing too many files, inventing APIs, skipping tests, rewriting style inconsistently, "
                "adding dependencies you did not ask for, weakening security checks, and confident commit messages that "
                "hide incomplete work. Your job is to find these before merge.",
            ),
            (
                "Review checklist",
                "1) Description matches diff. 2) Scope matches prompt. 3) No secrets. 4) Lockfiles only if intended. "
                "5) Tests updated when behavior changes. 6) Dangerous paths (auth, payments, migrations) get extra care. "
                "7) You can run the stated test plan. 8) Comments you leave are actionable.",
            ),
            (
                "Closing the loop",
                "Paste review comments back to the agent with: Address these review threads on branch X. Do not start "
                "unrelated refactors. Push commits. Then re-review. If the agent thrashs, take over manually for the last mile.",
            ),
            (
                "Recording evidence",
                "Save PR links and a short note of what you caught. This builds intuition faster than passive reading. "
                "In professional settings, this evidence also shows you are using AI responsibly.",
            ),
        ],
        "lab": {
            "title": "Lab 11 · Red-team an agent PR",
            "time": "75 minutes",
            "prep": [
                "Willingness to reject or heavily revise an agent PR.",
            ],
            "steps": [
                "Ask Grok Build for a slightly larger change: Add a Markdown glossary of 15 GitHub terms in docs/glossary.md and link it from README. Create a PR branch.",
                "Before reading comments, scan the file list. Note unexpected paths.",
                "Perform a full review using the checklist. Leave at least two comments in the PR or in chat for the agent.",
                "Have the agent push fixes. Confirm new commits appear on the PR.",
                "Run your manual test plan (click links, spell-check a sample).",
                "Either merge when satisfied or close the PR with a written reason—both outcomes are valid learning.",
                "Create docs/REVIEW_CHECKLIST.md containing your checklist. Merge it separately if needed.",
                "Write notes/week11.md: three defects you will always look for in agent PRs.",
            ],
            "done_when": [
                "Checklist file exists on the repo.",
                "You completed one full agent PR review cycle.",
                "Notes list three recurring defect types.",
            ],
        },
        "checklist": [
            "Used a written review checklist",
            "Agent addressed review feedback on-branch",
            "Merged or closed with a clear reason",
        ],
    },
    {
        "month": "Month 3 · GitHub with Grok Build",
        "num": 12,
        "title": "Teach the repo: AGENTS.md, rules, and skills",
        "focus": "Standing instructions beat repeating yourself in every chat.",
        "goals": [
            "Add an AGENTS.md that states install, test, and PR expectations.",
            "Know when to use rules vs a short policy doc.",
            "Prompt an agent to follow the new instructions on a fresh task.",
        ],
        "reading": [
            (
                "AGENTS.md",
                "AGENTS.md is a plain Markdown file at the repo root (and optionally in subfolders). Grok Build reads it "
                "so new chats inherit project norms: how to install, how to run tests, style constraints, and PR rules. "
                "Keep it short and true. Out-of-date instructions are worse than none.",
            ),
            (
                "Rules and skills",
                "Desktop project rules (.cursor/rules/*.mdc) can always-apply or attach by file pattern. Skills package "
                "procedures the agent loads when relevant. For this course, AGENTS.md plus AGENT_POLICY.md is enough to "
                "start. Add more structure when you see the same mistake twice.",
            ),
            (
                "Instructions that help GitHub workflows",
                "Spell out: default branch name, commit message style, squash preference, required test commands, "
                "directories not to touch, and how to name branches. Tell the agent to open draft PRs for risky work. "
                "Tell it to paste the test command output in the PR.",
            ),
            (
                "Month 3 retrospective",
                "You can assign GitHub work to Grok Build and review it. Month 4 adds cloud kickoff from GitHub itself, "
                "CI, larger planned features, and a capstone. Keep practicing small PRs; volume builds taste.",
            ),
        ],
        "lab": {
            "title": "Lab 12 · AGENTS.md that changes behavior",
            "time": "60 minutes",
            "prep": [
                "Practice repo on main.",
            ],
            "steps": [
                "Add AGENTS.md with: project summary, setup commands, test/verification steps for docs-only changes, branch naming weekNN-topic, squash merge preference, never commit secrets.",
                "Merge AGENTS.md via PR.",
                "Start a new Grok Build chat (fresh context). Prompt: Add notes/week12.md summarizing AGENTS.md in five bullets. Follow repo agent instructions. Open a branch and PR.",
                "Verify the agent used your branch naming and mentioned verification in the PR body. If not, tighten AGENTS.md and retry once.",
                "Ask: What instructions did you follow from AGENTS.md? Compare to the file.",
                "Update AGENT_POLICY.md with a pointer to AGENTS.md.",
                "Write a Month 3 retrospective in notes/month3.md and merge it.",
            ],
            "done_when": [
                "AGENTS.md is on main.",
                "A fresh-chat agent task followed at least one explicit instruction from it.",
                "Month 3 retrospective merged.",
            ],
        },
        "checklist": [
            "AGENTS.md published",
            "Fresh chat respected instructions",
            "Month 3 retrospective done",
        ],
    },
    {
        "month": "Month 4 · Real workflows and a capstone",
        "num": 13,
        "title": "Cloud agents and GitHub kickoff",
        "focus": "Start work from GitHub comments and the web so agents open PRs from an isolated machine.",
        "goals": [
            "Explain environment, Build, and secrets at a high level.",
            "Kick off a cloud agent with a ticket-quality prompt.",
            "Find the branch, artifacts, and PR the agent produced.",
        ],
        "reading": [
            (
                "Cloud agents need environments",
                "A cloud agent is only as good as its VM setup: repos cloned, dependencies installed, secrets available, "
                "network allowed. Admins connect GitHub/GitLab/Bitbucket/Azure DevOps. Agent-led setup can propose install "
                "scripts; you review and save. New runs start from a successful Build. Put test commands in AGENTS.md.",
            ),
            (
                "Kickoff surfaces",
                "Desktop Cloud dropdown, Grok Build web app, iOS app, Slack @Build, GitHub @cursor on issues/PRs, "
                "Bitbucket @build, Linear @Build, API. The comment or message is the whole assignment—include outcome, "
                "constraints, and how to test. Do not paste secrets into the comment.",
            ),
            (
                "Team steering",
                "Teammates on the same Grok Build team can open a shared run if they also have source-control access to "
                "the repo. Follow-ups use each sender's identity for billing and MCP. Agents from shared surfaces often "
                "run as a team service account so personal secrets stay off the machine.",
            ),
            (
                "If a run never starts",
                "Check sign-in, provider connection, write access, plan eligibility for cloud agents, and spend limits. "
                "If a secret is missing, add it in the dashboard and start a new agent—running agents do not see new secrets.",
            ),
        ],
        "lab": {
            "title": "Lab 13 · Cloud PR from a GitHub issue",
            "time": "80 minutes (plus wait time)",
            "prep": [
                "Cloud agents available on your plan, or pair with someone who can start one.",
                "If cloud is unavailable, simulate: run the same prompt locally and still open a PR—note the substitution.",
            ],
            "steps": [
                "Create GitHub issue: Agent task: add docs/cloud-lab.md explaining how this repo expects cloud PRs to be reviewed.",
                "Comment a kickoff (@cursor if configured, otherwise paste into Cloud agent UI) with outcome, path, constraints (docs only), test plan, and ask for a PR.",
                "Wait for the branch/PR. Open Files changed. Review with your checklist.",
                "Request fixes if needed. Merge only when satisfied.",
                "Confirm the issue closed if Fixes was used.",
                "Save the agent run URL and PR URL in notes/week13.md.",
                "List one environment improvement (missing tool, missing command in AGENTS.md) and implement it.",
            ],
            "done_when": [
                "A cloud (or simulated) agent PR for the issue exists.",
                "You reviewed and merged or rejected with notes.",
                "One environment/instruction improvement landed.",
            ],
        },
        "checklist": [
            "Kickoff written like a ticket",
            "Agent PR reviewed",
            "Environment lesson captured",
        ],
    },
    {
        "month": "Month 4 · Real workflows and a capstone",
        "num": 14,
        "title": "Checks, Actions, and agent-friendly CI",
        "focus": "Give agents a command that must pass before you trust the PR.",
        "goals": [
            "Add a simple GitHub Actions workflow or document a manual check script.",
            "Require the check on pull requests when you can.",
            "Teach AGENTS.md to run the same check locally.",
        ],
        "reading": [
            (
                "Why CI matters for agents",
                "Agents claim success easily. A red X on a PR is objective. Even a tiny workflow that verifies Markdown "
                "files exist or that a script runs gives you a gate. Expand CI as the project grows. Start small so it "
                "stays green and trusted.",
            ),
            (
                "GitHub Actions basics",
                "Workflows live in .github/workflows/*.yml. Events like pull_request start jobs on runners. Jobs run steps: "
                "checkout, setup, run commands. Status checks appear on the PR. Branch protection can require checks before "
                "merge. You need admin rights to enforce protection; on personal practice repos you still benefit from seeing checks.",
            ),
            (
                "Design checks agents can run",
                "Prefer deterministic commands: npm test, pytest, markdownlint, link checkers. Put the exact command in "
                "AGENTS.md. Ask agents to paste output. Avoid flaky tests; agents will thrash or ignore them.",
            ),
            (
                "Security note",
                "Do not print secrets in CI logs. Limit token permissions on workflows. Treat third-party actions carefully; "
                "pin versions. Agents should not be allowed to silently weaken workflows—review those diffs closely.",
            ),
        ],
        "lab": {
            "title": "Lab 14 · Add a minimal check",
            "time": "75 minutes",
            "prep": [
                "Practice repo with docs.",
            ],
            "steps": [
                "Add a script scripts/check-docs.sh (or .ps1) that fails if README.md or AGENTS.md is missing.",
                "Add a GitHub Actions workflow on pull_request that runs the script on ubuntu-latest.",
                "Open a PR that intentionally breaks the check (temporary). Confirm it fails. Fix and confirm it passes.",
                "Update AGENTS.md with the exact local command to run the check.",
                "Ask Grok Build to make a tiny docs fix and run the check. Confirm it does.",
                "If you can, enable branch protection requiring the check; otherwise document why not.",
                "Record the Actions run URLs in notes/week14.md.",
            ],
            "done_when": [
                "CI runs on pull requests.",
                "You saw both a failing and a passing run.",
                "AGENTS.md documents the check command.",
            ],
        },
        "checklist": [
            "Minimal CI exists",
            "Failure and pass observed",
            "Agent instructed to run the check",
        ],
    },
    {
        "month": "Month 4 · Real workflows and a capstone",
        "num": 15,
        "title": "Plan Mode for multi-file GitHub work",
        "focus": "For larger changes, approve a plan before any agent edits code.",
        "goals": [
            "Use Plan Mode (or an explicit plan prompt) for a multi-file improvement.",
            "Edit the plan until files, risks, and tests are specific.",
            "Build the plan into a PR and review it as carefully as Month 3 taught.",
        ],
        "reading": [
            (
                "When to plan",
                "Use a plan when multiple files change, when design choices exist, or when requirements are fuzzy. Skip "
                "plans for typos and tiny docs fixes. Planning is how you keep agents from improvising architecture.",
            ),
            (
                "What a good plan contains",
                "Goal, non-goals, files to touch, steps, test plan, risks, and rollback idea. If the plan says update "
                "everything, reject it. If it skips tests, reject it. You can save plans in-repo under docs/plans/ for history.",
            ),
            (
                "Build, then verify",
                "After approval, let the agent implement. If the result diverges, stop and return to the plan rather than "
                "stacking vague follow-ups. Prefer a clean second attempt over a messy pile of patches.",
            ),
            (
                "Team communication",
                "Paste the plan into the PR body or link docs/plans/…. Reviewers should challenge the plan, not only the diff. "
                "This is how AI-assisted work stays reviewable in companies.",
            ),
        ],
        "lab": {
            "title": "Lab 15 · Planned improvement PR",
            "time": "90 minutes",
            "prep": [
                "Grok Build with Plan Mode or a manual plan document.",
            ],
            "steps": [
                "Choose a multi-file improvement: e.g., reorganize notes/ with an index, cross-links, and README pointer.",
                "Enter Plan Mode (Shift+Tab) or prompt: Research and write a plan in docs/plans/week15.md. Do not edit other files until I approve.",
                "Edit the plan until specific. Approve explicitly.",
                "Ask the agent to implement exactly the plan on branch week15-plan-build and run the Week 14 check.",
                "Open a PR. Paste or link the plan. Review with the agent checklist.",
                "Request changes against the plan if the diff invents extra scope.",
                "Merge when the plan and diff agree and checks pass.",
                "Write notes/week15.md: what the plan prevented.",
            ],
            "done_when": [
                "A written plan existed before implementation.",
                "The PR matched the plan closely.",
                "Checks passed.",
            ],
        },
        "checklist": [
            "Used a plan before coding",
            "Rejected or trimmed scope at least once if needed",
            "Merged a multi-file PR cleanly",
        ],
    },
    {
        "month": "Month 4 · Real workflows and a capstone",
        "num": 16,
        "title": "Capstone: ship a real contribution",
        "focus": "Combine GitHub basics and Grok Build into one finished, reviewed delivery.",
        "goals": [
            "Complete an end-to-end contribution with issue → branch → agent assist → CI → review → merge.",
            "Publish a short portfolio note with links.",
            "Set a sustainable weekly practice habit after the course.",
        ],
        "reading": [
            (
                "Capstone options",
                "Option A: Improve your practice repo into a polished learning portfolio (structure, docs, CI, policies). "
                "Option B: Make a documentation or test PR on a public open-source repo using the same discipline. "
                "Option C: At work (with permission), land a small internal docs/tooling PR with agent assistance. "
                "Pick one. Finishing beats ambition.",
            ),
            (
                "Evidence of competence",
                "Save: issue link, PR link, CI run, review notes, and a paragraph on what the agent did versus what you did. "
                "This separation matters ethically and professionally. You are learning to supervise AI, not hide it.",
            ),
            (
                "After the course",
                "Suggested habit: two focused sessions a week. One human-only GitHub practice (review, issues). One "
                "agent-assisted PR with strict review. Keep AGENT_POLICY.md updated when something goes wrong. Re-read "
                "Month 1 notes if you feel rusty—basics prevent outages.",
            ),
            (
                "Congratulations",
                "If you completed the labs, you can operate GitHub without fear and use Grok Build as a teammate you "
                "supervise. That combination is the point of this textbook. Keep shipping small, reviewed changes.",
            ),
        ],
        "lab": {
            "title": "Lab 16 · Capstone delivery",
            "time": "2–4 hours across a few days",
            "prep": [
                "Choose Option A, B, or C.",
                "Schedule two calendar blocks so you actually finish.",
            ],
            "steps": [
                "Write a capstone issue with outcome and test plan.",
                "Produce a plan (Plan Mode or docs/plans/capstone.md) and approve it.",
                "Use Grok Build for implementation help on a branch. Run CI checks.",
                "Open a PR. Perform a full agent-aware review. Invite a human reviewer if possible.",
                "Merge only when checks pass and you understand every file.",
                "Create PORTFOLIO.md with links and a human-vs-agent responsibility paragraph. Merge it.",
                "Write a final retrospective: hardest lab, biggest mistake, next skill to learn.",
                "Schedule recurring practice sessions for the next four weeks.",
            ],
            "done_when": [
                "Capstone PR merged (or submitted upstream).",
                "PORTFOLIO.md published with links.",
                "Retrospective and calendar habit exist.",
            ],
        },
        "checklist": [
            "End-to-end contribution finished",
            "Portfolio note written",
            "Ongoing practice scheduled",
        ],
    },
]
