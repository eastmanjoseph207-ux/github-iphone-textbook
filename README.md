# GitHub on iPhone 16 — Textbook

A comprehensive 16-week textbook on using GitHub on iPhone 16.

## Read it (recommended)

GitHub’s in-browser PDF viewer often blocks or fails on iPhone. Use one of these instead:

1. **Web textbook (easiest on iPhone):** open the published app from this chat’s **Publish** control after it’s confirmed, or open `web/index.html` in the repo.
2. **Direct PDF download (skips the GitHub preview):**  
   https://raw.githubusercontent.com/eastmanjoseph207-ux/github-iphone-textbook/cursor/github-iphone-textbook-pdf-64aa/GitHub_on_iPhone_16_Textbook.pdf  
   On iPhone: tap the link → Share → Save to Files / Books.

## Files

- [`web/index.html`](./web/index.html) — browser-readable textbook
- [`GitHub_on_iPhone_16_Textbook.pdf`](./GitHub_on_iPhone_16_Textbook.pdf) — printable PDF
- [`web/pdf/GitHub_on_iPhone_16_Textbook.pdf`](./web/pdf/GitHub_on_iPhone_16_Textbook.pdf) — same PDF next to the web reader

## Rebuild

```bash
pip install reportlab
python3 textbook/build_pdf.py
python3 textbook/build_html.py
```

## Weeks at a glance

1. Set up your mobile GitHub workspace  
2. GitHub app navigation fluency  
3. Repositories: read, watch, and orient  
4. Issues: triage, label, and reply  
5. Pull requests: open, describe, and track  
6. Code review on a small screen  
7. Markdown, mentions, and mobile writing  
8. Notifications mastery  
9. Safari, github.dev, and lightweight edits  
10. Gists, snippets, and scratch pads  
11. Projects, boards, and planning lite  
12. Actions, checks, and CI from your pocket  
13. Security alerts and safe mobile habits  
14. Organizations, teams, and collaboration norms  
15. Speed tools: Shortcuts, widgets, and routines  
16. Capstone: ship a full mobile contribution  
