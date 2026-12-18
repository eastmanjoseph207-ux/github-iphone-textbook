# Study manuals and courses

Original teaching materials in this repo. They are not official publications of the products they cover.

## GitHub Four-Month Course (recommended)

Extensive textbook curriculum: GitHub basics first, then GitHub with Grok Build. Sixteen weeks of reading plus required labs.

- PDF: [`GitHub_Four_Month_Course.pdf`](./GitHub_Four_Month_Course.pdf)
- Browser reader: [`web/github-course/index.html`](./web/github-course/index.html)

```bash
pip install reportlab
python3 textbook/build_github_course.py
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
- Browser reader: [`web/index.html`](./web/index.html)

```bash
pip install reportlab
python3 textbook/build_pdf.py
python3 textbook/build_html.py
```
