# CC Mock Exam

A free mock exam site for the **ISC2 Certified in Cybersecurity (CC)** exam, mapped to the exam outline that took effect on **1 September 2026**.

**Use it online:** https://rattanapolc.github.io/cc-mock-exam-public/

It runs entirely in your browser. Progress is saved on your device only (browser local storage); nothing is sent to a server. You can also download `index.html` and open it offline.

## Features
- **Full mock exam:** 100 questions in 120 minutes, weighted by domain (24 / 17 / 20 / 22 / 17), with an optional CAT-style mode (no going back).
- **Quick quiz:** 25, 50 or 75 timed questions.
- **Domain drill:** study mode with instant explanations and links to free video courses.
- **Weak-spot review:** questions you missed or often get wrong.
- **Results:** estimated score out of 1000 against the 700 pass mark, a domain breakdown, and an answer review.
- **Progress:** score trend, accuracy by domain, and history.
- **JSON import** for your own questions.

## Question bank
328 original questions with explanations, covering all five domains and the AI-related topics added in the 2026 outline.

| Domain | Weight | Questions |
|---|---|---|
| 1. Security Principles | 24% | 62 |
| 2. Security Governance | 17.3% | 64 |
| 3. Identity and Access Management (IAM) Concepts | 20% | 63 |
| 4. Networking and Cloud Security Concepts | 21.3% | 65 |
| 5. Security Operations and Incident Response | 17.3% | 74 |

## Project layout
```
bank/        question sources (plain text)
app.html     app template
build.py     validates the bank and builds index.html
index.html   built single-file app (served by GitHub Pages)
```

## Question format (`bank/*.txt`)
```
# D4
## 4.1 Network security
Q: Which port does HTTPS use by default?
- 80
* 443
- 22
- 3389
E: HTTPS uses TCP 443.
```
`*` marks the correct option. Mark two options with `*` and add "(Choose TWO)" to the question for multi-select items.

## Build
```
python3 build.py --out index.html
```

## Disclaimer
This is an independent study tool, not affiliated with or endorsed by ISC2. The scaled score is an estimate (raw % × 1000), because ISC2's CAT scoring is not public. Questions are original and written for practice; they are not actual exam questions.
