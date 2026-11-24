"""One guard per row of Table B in FAILURE_MODES.md.

The lab says: write the except block for each row of the table, beside the row
it came from. This is that, as code you can import.

Week 7 imports this module directly. That is the point - the failure handling
is written in Week 5, from the table, before the application exists. Writing
it afterwards is how you end up with `except Exception: print("Error")`.

Each guard either returns quietly or raises SpecReviewError with the exact
message from the table. main() catches that one type, prints the message, and
exits 1 - so the program never shows a traceback for a failure we predicted.
"""

from pathlib import Path

PDF_MAGIC = b"%PDF-"
MIN_USEFUL_CHARS = 50


class SpecReviewError(Exception):
    """A failure we predicted in Table B.

    One exception type for all six rows, because the caller does the same
    thing with all of them: print the message, exit 1. The distinction we
    care about is predicted vs unpredicted, and that is exactly the line
    this type draws. Anything that is NOT a SpecReviewError is a bug we did
    not foresee, and those should show a traceback.
    """


# --- F4: GEMINI_API_KEY not set ------------------------------------------
# Checked FIRST, before the PDF is read. Reading a 40-page PDF and then
# discovering there is no key wastes the user's time for no reason.

def check_api_key(environ):
    """Row F4. Raises if there is no usable API key."""
    if not environ.get("GEMINI_API_KEY", "").strip():
        raise SpecReviewError(
            "GEMINI_API_KEY is not set. Copy .env.example to .env."
        )


# --- F1: the path does not exist -----------------------------------------

def check_file_exists(path):
    """Row F1. Raises if the path is missing or is a directory."""
    path = Path(path)
    if not path.is_file():
        raise SpecReviewError(f"Cannot find {path}")
    return path


# --- F2: the file is not a PDF -------------------------------------------
# Checked by reading the first five bytes rather than trusting the file
# extension, because anything can be renamed to .pdf.

def check_is_pdf(path):
    """Row F2. Raises if the file does not start with the PDF magic bytes."""
    path = Path(path)
    with path.open("rb") as handle:
        if handle.read(len(PDF_MAGIC)) != PDF_MAGIC:
            raise SpecReviewError(f"Cannot read {path} as a PDF")
    return path


# --- F3: the PDF has no text layer ---------------------------------------
# The message names the likely cause. "No text found" is accurate and leaves
# the user stuck; the second half is the sentence that saves a support email.

def check_has_text(text, path):
    """Row F3. Raises if extraction produced nothing useful."""
    if len(text.strip()) < MIN_USEFUL_CHARS:
        raise SpecReviewError(f"No text found in {path} - is it a scanned image?")
    return text


# --- F5: the API call failed ---------------------------------------------
# Catches whatever the SDK raises and re-raises it as a predicted failure,
# naming the cause. Week 13 replaces this with retry and backoff; for now,
# failing clearly once is the right behaviour and FAILURE_MODES.md says so.

def wrap_api_failure(exc):
    """Row F5. Turn an SDK exception into a message a human can act on."""
    return SpecReviewError(f"Gemini call failed: {type(exc).__name__}: {exc}")


# --- F6: output/ does not exist ------------------------------------------
# No message. A missing output directory is not the user's problem, and
# discovering it AFTER the API call has been paid for is pure waste.

def ensure_output_dir(path):
    """Row F6. Create the output directory if it is missing. Never raises."""
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)
    return path


# --- AC-5: the model invented a quote ------------------------------------
# NOT a row in Table B, on purpose. There is no exception for this - the
# program runs perfectly and returns a confident, fabricated quote. It is
# caught after the fact by checking the response against the source.

def find_invented_quotes(findings_text, source_text):
    """Return every quoted phrase in the findings that is not in the source.

    This is the check behind AC-5. It is here rather than in Table B because
    a failure the program cannot notice by crashing needs a different kind of
    defence: verification, not exception handling.
    """
    import re

    quotes = re.findall(r'"([^"]{10,})"', findings_text)
    normalised_source = " ".join(source_text.split()).lower()
    return [q for q in quotes if " ".join(q.split()).lower() not in normalised_source]
