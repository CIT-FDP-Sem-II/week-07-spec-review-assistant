# Failure Modes — Spec Review Assistant

Two tables. They look similar and they are not, and mixing them up is the
most common mistake in this week.

| Table | Question it answers | Used for |
|---|---|---|
| **A. Likelihood × Impact** | Which failures matter most? | Deciding **what to fix first** |
| **B. Trigger / Effect / Mitigation / Message** | What exactly happens, and what do we print? | Deciding **what to write** |

Table A is for prioritising. Table B is for building. You need both: Table A
alone gives you a ranked list of problems you have not solved, and Table B
alone gives you twenty handlers when four would have done.

---

## Table A — Likelihood × Impact

Rate each 1–5. Priority = likelihood × impact.

| # | Failure | Likelihood | Impact | Priority | Mitigate first? |
|---|---------|-----------:|-------:|---------:|---|
| 1 | The PDF path does not exist (typo, wrong folder) | 5 | 3 | **15** | **yes** |
| 2 | The API call fails — bad key, rate limit, timeout | 4 | 4 | **16** | **yes** |
| 3 | The model invents a quote that is not in the spec | 3 | 5 | **15** | **yes** |
| 4 | The PDF is a scan with no text layer | 2 | 4 | 8 | no |
| 5 | The model returns findings in the wrong format | 3 | 2 | 6 | no |

### The one I would mitigate first, and why

**#2, the failed API call** — priority 16.

Not because it is the most damaging in isolation (#3 is worse when it
happens), but because of what failing badly looks like. If the API call throws
and nothing catches it, the student sees a 15-line traceback ending in an
HTTP error and concludes their *PDF* is broken. They then spend twenty minutes
debugging the wrong half of the program.

#1 is more likely but far cheaper: "file not found" is a failure people
already know how to read.

#3 is the most damaging — a fabricated quote sends you editing a line of your
spec that does not exist — but it cannot be fixed with an `except` block. It
needs AC-5 (every quote must appear verbatim in the source) checked after the
fact. **That is the real lesson of this table: not every failure mode is an
exception.**

---

## Table B — Trigger / Effect / Mitigation / Message

Four columns, and the fourth is the one students skip. **Write the exact
message now**, while you still remember what the failure means. In Week 7 you
will be in a hurry and you will write "Error occurred".

| # | Trigger | Effect if unhandled | Mitigation | Exact message shown |
|---|---------|---------------------|------------|---------------------|
| **F1** | Path given does not exist | `FileNotFoundError` traceback | Check before opening; exit 1 | `Cannot find <path>` |
| **F2** | File exists but is not a PDF, or is corrupt | `pypdf` raises mid-parse | Catch the parse error; exit 1 | `Cannot read <path> as a PDF` |
| **F3** | PDF parses but yields no text (a scan) | Empty prompt sent; one API call wasted on nothing | Check text length before calling; exit 1 | `No text found in <path> - is it a scanned image?` |
| **F4** | `GEMINI_API_KEY` not set | SDK error at client construction | Check at start-up, **before** reading the PDF; exit 1 | `GEMINI_API_KEY is not set. Copy .env.example to .env.` |
| **F5** | API call fails — rate limit, timeout, bad key | Traceback; findings already extracted are lost | Catch; exit 1 with the cause named | `Gemini call failed: <reason>` |
| **F6** | `output/` does not exist | `FileNotFoundError` on write, **after** the API call has been paid for | Create the directory before writing | *(no message — just create it)* |

### Notes on the messages

**F3 names the likely cause.** "No text found" is accurate and leaves the user
stuck. "is it a scanned image?" is the sentence that saves the support email.

**F4 is checked before F1.** Reading a 40-page PDF and *then* discovering
there is no key wastes the user's time for no reason. Cheapest check first.

**F6 has no message** because it is not the user's problem. A missing output
directory is something the program should quietly fix. Not every row in this
table ends in a message — some end in "do the obvious thing silently".

### What is deliberately **not** here

Row 3 of Table A — the model inventing a quote. There is no `except` block for
it. It is caught by **AC-5**, after the response comes back, by checking that
each quoted phrase appears verbatim in the extracted text.

If you find yourself writing an `except` for something the program cannot
detect by failing, you are in the wrong table.

---

## Second-order effects

Systems thinking: what does each mitigation *cause*?

| Mitigation | Second-order effect | Is that acceptable? |
|---|---|---|
| F4 checked first | A user with a valid PDF and no key never finds out whether their PDF was readable | Yes — they cannot proceed anyway |
| F5 exits rather than retries | A transient rate limit costs the whole run and one wasted call | For now, yes. **Week 13 replaces this with retry and backoff** — this is the exact gap that motivates it |
| F3 refuses scanned PDFs | A user with a scan has no path forward at all | Acceptable, and it is in Out of Scope in `SPEC.md`. Being out of scope means saying so clearly, not pretending the case does not exist |
| F1 exits on a bad path | Running over a folder of specs stops at the first typo | Acceptable at this scale. It would not be if the tool ran unattended |

That F5 row is the one to notice. A failure mode you choose not to fix is a
decision, and a decision belongs in writing where the next person can find it.
