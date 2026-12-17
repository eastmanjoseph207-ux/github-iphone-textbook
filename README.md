# Study manuals

Original teaching manuals in this repo. They are not official publications of the products they cover.

## Grok Build Textbook Manual

A practical course for the desktop app, the `grok` terminal, and cloud agents.

- PDF: [`Grok_Build_Textbook_Manual.pdf`](./Grok_Build_Textbook_Manual.pdf)
- Read in the browser: [`web/grok-build/index.html`](./web/grok-build/index.html)

```bash
pip install reportlab
python3 textbook/build_grok_manual.py
```

## PenTest+ PT0-003 Study Manual

Study manual for the **CompTIA PenTest+** cybersecurity penetration testing exam (**PT0-003**).

- PDF: [`PenTest_Plus_PT0-003_Study_Manual.pdf`](./PenTest_Plus_PT0-003_Study_Manual.pdf)

```bash
pip install reportlab
python3 study_manual/build_pentest_manual.py
```

## GitHub on iPhone 16

A 16-week textbook for day-to-day GitHub work on an iPhone 16.

- PDF: [`GitHub_on_iPhone_16_Textbook.pdf`](./GitHub_on_iPhone_16_Textbook.pdf)
- Read in the browser: [`web/index.html`](./web/index.html)

```bash
pip install reportlab
python3 textbook/build_pdf.py
python3 textbook/build_html.py
```
