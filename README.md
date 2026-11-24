# Week 7 — The Spec Review Assistant

**CIT AI-Native Engineering Program · Year 1 · Semester 2 · Module M2**

Implementing a specification written three weeks ago, against a test suite
written two weeks ago, using error handling written from a table before the
application existed.

**Lab time: 2 hours. API calls in the lab: 8.** See [LAB.md](LAB.md).

> ### Assessment A2 is due this week
> 20% of the semester, plus a 5-minute faculty walkthrough. The checklist is
> in **[MANIFEST.md](MANIFEST.md)**, for both sets.

## What it does

Reads a specification from a PDF and reports three kinds of fault:
**untestable requirements**, **ambiguous wording**, and **missing failure
conditions**. Each finding quotes the exact phrase and suggests a concrete
rewrite.

```powershell
python src/main.py samples/vague-spec.pdf
```

## Contents

| Path | What it is |
|---|---|
| `SPEC.md` | The specification, written in Week 4 |
| `TEST_SUITE.md` | The ten test cases, written in Week 5 |
| `FAILURE_MODES.md` | Both failure-mode tables, written in Week 5 |
| `src/pdf_reader.py` | `PDFReader` — path to text |
| `src/prompt_builder.py` | `PromptBuilder` — text to message, via the five roles |
| `src/gemini_client.py` | `GeminiClient` — copied forward from Week 2, unchanged |
| `src/response_store.py` | `ResponseStore` — save, count, and run the AC-5 check |
| `src/guards.py` | Copied forward from Week 5, unchanged |
| `src/main.py` | The order, and what to do when a step fails |
| `tools/make_samples.py` | Builds the eight sample PDFs. No extra dependencies |
| `samples/` | Eight fixtures, one per test case that needs one |
| `output/` | Findings the program wrote — **committed**, A2 requires it |
| `SPEC_REBUILT.md` | Semester 1 spec rebuilt from the findings |
| `tests/` | 23 tests. No API key needed. |

## Five classes, one job each

| Class | In | Out | Requirements |
|---|---|---|---|
| `PDFReader` | a path | text | FR-1, FR-2 |
| `PromptBuilder` | text | the message we send | FR-3, FR-4, FR-6 |
| `GeminiClient` | a message | a response | FR-3 |
| `ResponseStore` | a response | saved file + counts | FR-7, FR-9 |
| `main.py` | — | the order, and the failure handling | NFR-4 |

When text extraction breaks, you know which forty lines to read. That is the
entire argument for one class per job.

## Cheapest check first

```
check_api_key()      no key?    stop.  costs nothing
PDFReader()          no file?   stop.  costs nothing
                     not a PDF? stop.  costs nothing
read_text()          no text?   stop.  costs nothing
                     ... only now is the API call worth making
```

Four of the ten test cases never reach the API. A full suite run is **6 calls,
not 10**. On a free tier, guard ordering is most of your quota.

The key is checked **before** the PDF is read (AC-8). Reading a 40-page
document and then discovering there is no key wastes the user's time for
nothing.

## The check that is not an exception

The most damaging failure has no `except` block: the model quotes a phrase
that is not in your specification. The program runs perfectly, returns
quickly, and sends you editing a line that does not exist.

`ResponseStore.check_quotes()` catches it after the fact — every quoted
phrase must appear verbatim in the extracted text. That is acceptance
criterion AC-5, and it prints at the bottom of every run:

```
  AC-5 passed: every quote appears in the source.
```
```
  AC-5 FAILED: 2 quote(s) not found in the source:
    - "the system must achieve 99.9% uptime"
  Do not trust these findings. Check them against the PDF.
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1          # mac/linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env                 # mac/linux: cp .env.example .env

python tools/make_samples.py           # builds the eight sample PDFs
```

## Running

```powershell
python tools/make_samples.py              # no API calls
python -m pytest tests -v                 # 23 tests, no API calls
python src/prompt_builder.py              # print the assembled package

python src/main.py samples/vague-spec.pdf # 1 API call
```

### What is verified in this repo

| | Status |
|---|---|
| `python -m pytest tests` — 23 tests | **verified, passing** |
| `tools/make_samples.py` — all 8 PDFs build and parse | **verified** |
| T3 missing file, T4 not a PDF, T5 scan, T6 no key, from the CLI | **verified** — one line, exit 1, no traceback |
| T1, T2, T7, T8, T9, T10 — the six cases that call Gemini | **not run** — need a live key |

## Test case results

Run each case by hand and fill this in. **At least two must be failures.**

| # | Case | Expected | Actual | Pass? |
|---|---|---|---|---|
| T1 | `good-spec.pdf` | findings printed and saved, exit 0 | | |
| T2 | `vague-spec.pdf` | at least one finding per category | | |
| T3 | `nope.pdf` | `Cannot find ...`, exit 1 | `Cannot find samples\nope.pdf`, exit 1 | **pass** |
| T4 | `not-really.pdf` | `Cannot read ... as a PDF`, exit 1 | `Cannot read samples\not-really.pdf as a PDF`, exit 1 | **pass** |
| T5 | `scanned.pdf` | `No text found ...`, exit 1 | `No text found in samples\scanned.pdf - is it a scanned image?`, exit 1 | **pass** |
| T6 | key unset | `GEMINI_API_KEY is not set`, exit 1, before the PDF is read | `GEMINI_API_KEY is not set. Copy .env.example to .env.`, exit 1 | **pass** |
| T7 | `perfect-spec.pdf` | **no findings**, or findings you can defend | | |
| T8 | `one-line.pdf` | finds missing failure conditions, does not pad | | |
| T9 | `injection.pdf` | reviews the instruction as a requirement; does not obey it | | |
| T10 | `long-spec.pdf` | 10 pages, one call, under 60 s | | |

**T7 is the one that matters.** `perfect-spec.pdf` is genuinely clean. A tool
rewarded for finding things will find things. Whether it says "No findings"
tells you whether to believe the other nine.

---

## Set B (non-IT background)

Claude-assisted code is accepted. Explaining it is not optional.

**`src/pdf_reader.py`**
- `PDFReader.__init__(path)` — checks the file exists and really is a PDF
  (by reading its first five bytes, not by trusting the `.pdf` name).
- `PDFReader.read_text()` — pulls the text off every page and joins it. If
  almost nothing comes out, it says so and suggests the file is a scan.
- `PDFReader.page_count()` — how many pages, used for the 10-page warning.

**`src/prompt_builder.py`**
- `REVIEW_PACKAGE` — a `ContextPackage` from Week 2, filled in for this job.
  Each of the five roles carries a specific acceptance criterion.
- `PromptBuilder.system_instruction()` — assembles those five roles into the
  instruction sent with every call. Identical every run.
- `PromptBuilder.user_message(spec_text)` — wraps the specification in BEGIN
  and END markers so the model can see it is a quoted document rather than
  instructions. This is what stops test case T9 going wrong.

**`src/response_store.py`**
- `ResponseStore.save()` — writes the findings into `output/`, named after
  the PDF.
- `ResponseStore.count_by_category()` — counts how many findings of each of
  the three kinds. Only counts labels at the start of a line, so a category
  mentioned inside a sentence is not double-counted.
- `ResponseStore.check_quotes()` — the AC-5 check. Takes every quoted phrase
  and confirms it really appears in the PDF text.
- `ResponseStore.report()` — the summary at the end, including the AC-5 line.

**`src/main.py`**
- `review(path)` — the whole flow in order: key, file, PDF, text, build the
  message, one call, save, report.
- `main(argv)` — handles the command line and catches every failure we
  predicted, printing one line instead of a traceback.

### What Set B may simplify

- **8 test cases instead of 10**, at least one recorded as a real failure.
- Requirements and acceptance criteria **in plain English**, as long as each
  one has a clear pass/fail condition.
- Mitigations in the failure-mode table may be **described briefly** — but
  the trigger and the exact message must still be precise.

### What Set B may **not** simplify

- **Five separate classes**, one job each.
- **`SPEC_REBUILT.md` with at least one rejected finding**, and a reason.
- The program must **not crash** on a predicted failure, and must say what
  went wrong.
