"""Spec Review Assistant - reads a specification from a PDF and reports faults.

    python src/main.py samples/vague-spec.pdf

Uses 1 API call per run.

Five classes, one job each:
    PDFReader      path -> text
    PromptBuilder  text -> the message we send
    GeminiClient   message -> response
    ResponseStore  response -> saved file + counts
    main           the order they go in, and what to do when one fails

The guard order is the whole of NFR-4 and most of the API budget: every cheap
check runs before the expensive one. Four of the ten test cases never reach
the API at all.
"""

import os
import sys

from dotenv import load_dotenv

from gemini_client import GeminiClient, MissingKeyError
from guards import SpecReviewError, check_api_key, wrap_api_failure
from pdf_reader import PDFReader
from prompt_builder import PromptBuilder
from response_store import ResponseStore

OUTPUT_DIR = "output"
MAX_PAGES = 10  # NFR-1


def review(pdf_path):
    """Run one review. Raises SpecReviewError for anything we predicted."""
    # F4 first: reading a 40-page PDF and then finding there is no key
    # wastes the user's time for nothing. AC-8 checks this ordering.
    load_dotenv()
    check_api_key(os.environ)

    # F1, F2, F3: all cheap, all before the API call.
    reader = PDFReader(pdf_path)
    pages = reader.page_count()
    text = reader.read_text()

    if pages > MAX_PAGES:
        print(f"Warning: {pages} pages exceeds the {MAX_PAGES}-page limit in NFR-1.")

    print(f"Read {pdf_path}: {pages} page(s), {len(text.split())} words.")
    print("Sending 1 API call...\n")

    builder = PromptBuilder()
    try:
        client = GeminiClient()
        findings = client.ask(
            builder.user_message(text, source_name=pdf_path),
            system=builder.system_instruction(),
        )
    except MissingKeyError:
        raise
    except Exception as exc:
        # F5. Week 13 replaces this with retry and backoff; failing clearly
        # once is the documented behaviour for now.
        raise wrap_api_failure(exc) from exc

    store = ResponseStore(OUTPUT_DIR)
    saved = store.save(pdf_path, findings)

    print(findings)
    print(store.report(findings, text))
    print(f"\nWritten to {saved}")
    return findings


def main(argv):
    if len(argv) != 2:
        print("usage: python src/main.py <path to spec pdf>")
        return 2

    try:
        review(argv[1])
    except (SpecReviewError, MissingKeyError) as exc:
        # Every failure we predicted ends here: one line, no traceback (NFR-4).
        # Anything that is NOT one of these is a bug we did not foresee, and
        # those are allowed to show a traceback - that is the line the
        # SpecReviewError type draws.
        print(exc)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
