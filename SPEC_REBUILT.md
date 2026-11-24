# SPEC_REBUILT — Semester 1 Specification, Rebuilt

**Required for Assessment A2.** Your Semester 1 specification, rebuilt from
the findings your application produced.

Three rules:

1. **Every change is traceable to a finding.** No silent improvements.
2. **At least one finding is rejected**, with the reason.
3. The rejection is graded as hard as the acceptances.

---

## 1. Where the findings came from

| Source | File |
|---|---|
| My own reading, Week 4 | `worksheets/ambiguity-hunt.md` (Week 4 repo) |
| My own reading, Week 6 | `findings/by-hand.md` (Week 6 repo) |
| One-shot prompt, Week 6 | `findings/<spec>-model-<stamp>.md` (Week 6 repo) |
| **My application**, Week 7 | `output/<spec>-findings.md` (this repo) |

## 2. The comparison

| | Count | Notes |
|---|------:|-------|
| Caught — the app found it **and** I had found it by hand | | |
| Missed — I found it, the app did not | | |
| New — the app found it and it is **real** | | |
| Wrong — the app found it and I reject it | | |

### What this tells me about the tool

> Two or three sentences. Not "it worked well" — where is it reliable, and
> where would you not trust it?

---

## 3. Changes made, each traceable to a finding

| # | Finding (quote the app's output) | Requirement changed | Before | After |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |

---

## 4. Findings rejected

**At least one. This section is required.**

| # | Finding | Why I rejected it |
|---|---|---|
| 1 | | |

A good reason is specific. These are all real and all acceptable:

- *"The quote is not in my spec. I searched for it word for word and it does
  not appear — the model paraphrased and presented it as a quotation. AC-5
  flagged this automatically."*
- *"It is already answered by my Out of Scope section, which the model read
  but did not apply."*
- *"The suggested rewrite is more precise but wrong — it assumes the file is
  always UTF-8, and my FR-2 deliberately accepts latin-1 as well."*
- *"It is a comment on whether the product is a good idea, which the spec says
  is out of scope for the reviewer."*

A bad reason is "I disagree". Say what the model got wrong about **your**
document.

---

## 5. The rebuilt specification

> Paste your full rebuilt Semester 1 spec here, or link to it. All six
> components. The change log at the bottom carries a row per change above.

---

## 6. What the spec got wrong, and what it did not say

> This is the Week 7 reflection, and it is the part faculty will push on in
> the walkthrough.

**What the spec got right:**

> Which requirements survived implementation unchanged?

**What it missed:**

> What did you have to build that no requirement mentioned? There is always
> something. The output directory? The page-count warning? The usage message
> for the wrong number of arguments?

**What you had to decide that it did not say:**

> This is the important one. Where did the spec leave you a choice, and what
> did you choose? Every such gap is a requirement you did not write.

> *Worked example:* my SPEC.md said findings go in three categories but never
> said what to do when the spec is clean. I decided on "No findings." plus a
> one-line reason, and added it to the Metadata role. That was a decision the
> spec should have made for me, and it only surfaced because test case T7
> existed.
