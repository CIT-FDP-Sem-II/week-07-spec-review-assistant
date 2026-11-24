# Assessment A2 — SDD Specification Portfolio

**Due: Week 7 · Weight: 20% · Individual · GitHub repository + 5-min faculty walkthrough**

The largest single assessment before the capstone. The checklist below is what
the grader works from.

---

## Set A (IT background)

### Required artefacts

- [ ] **`SPEC.md`** — six components, written in **Week 4**, acceptance
      criteria mapped to numbered requirements
- [ ] **The implementation**, as modular Python, one class per job:
  - [ ] `PDFReader` — path to text
  - [ ] `PromptBuilder` — text to message
  - [ ] `GeminiClient` — message to response
  - [ ] `ResponseStore` — response to saved file and counts
  - [ ] `main.py` — the order, and what to do when one fails
- [ ] **Your Semester 1 specification as a PDF**, in the repo
- [ ] **The findings the program wrote** — committed in `output/`
- [ ] **10 test-case results recorded in the README** (run by hand)
- [ ] **`SPEC_REBUILT.md`** — Semester 1 spec rebuilt from the findings
  - [ ] every change traceable to a finding
  - [ ] **at least one finding rejected, with the reason given**
- [ ] Defended in a **5-minute faculty walkthrough**

### Graded on

| Criterion | What the grader looks for |
|---|---|
| Specification quality | Six components; criteria binary and mapped; NFRs quantified |
| Program structure | Five classes, one job each. No class reaching into another's work |
| PDF and API integration | Real extraction, real call, context package used — not a bare prompt |
| File and exception handling | Every row of the Week 5 Table B has a guard; no traceback on a predicted failure |
| The rebuilt specification | Changes traceable; **at least one rejection, well argued** |

---

## Set B (non-IT background)

Same application, same five classes. Claude-assisted code accepted.

- [ ] Requirements and acceptance criteria **may be in plain English**,
      provided each states a clear **pass/fail** condition
- [ ] **Failure modes must name the trigger and the exact message the program
      shows.** Mitigation may be described briefly
- [ ] **README explains what each class does**
- [ ] **Test suite: 8 cases** recorded in the README, **at least one a real
      failure**
- [ ] **`SPEC_REBUILT.md` required**, each change traceable to a finding
- [ ] Same 5-minute faculty walkthrough

### Graded on

| Criterion | What the grader looks for |
|---|---|
| Clarity and testability of criteria | Could someone else run each one and agree on the result? |
| Program structure | Five separate files, each doing one thing |
| Whether it works end to end | PDF in, findings out, file written |
| Error handling | It does not crash, and it says what went wrong |
| The rebuilt specification | Changes traceable; at least one rejection |

---

## The walkthrough

Five minutes. Faculty will **challenge every acceptance criterion**. Expect:

| They ask | You should be able to |
|---|---|
| "Show me AC-5 passing." | Run it, and show the AC-5 line in the summary |
| "Show me AC-5 **failing**." | You should have an example — the model does invent quotes |
| "What happens with no key?" | Run it. One line, exit 1, no traceback, **before** the PDF is read |
| "Which finding did you reject, and why?" | Answer from `SPEC_REBUILT.md` section 4, specifically |
| "Which test case failed?" | Name it. **"All ten passed" is a worse answer than a named failure** |
| "What did the spec not say?" | `SPEC_REBUILT.md` section 6 |

## Call budget for the whole assessment

| Run | Calls |
|---|---|
| T1, T2, T7, T8, T9, T10 (six cases that reach the API) | 6 |
| T3, T4, T5, T6 (fail before the call) | 0 |
| Your own Semester 1 spec | 1 |
| Re-run after a fix | 1–2 |
| **Total** | **8–9** |

Nine calls for a 20% assessment. The guard ordering is why.

---

## Before you submit

- [ ] `git status` shows no `.env`
- [ ] `output/` **is** committed (this repo's `.gitignore` allows it)
- [ ] `python -m pytest tests` passes
- [ ] `python tools/make_samples.py` regenerates the sample PDFs
- [ ] The 10-case results table in the README is filled in from **real runs**
- [ ] **At least two of the ten are recorded as failures**
- [ ] `SPEC_REBUILT.md` section 4 has at least one rejected finding
