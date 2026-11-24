"""PDFReader - one job: turn a PDF path into text.

FR-1  accepts a path to a PDF
FR-2  extracts the text of every page

It does not know what a specification is, what Gemini is, or what a finding
is. That is the point of one class per job: when text extraction breaks, you
know which 40 lines to read.

The guards come from Week 5 - rows F1, F2 and F3 of the failure mode table.
They were written before this class existed.
"""

from pathlib import Path

from pypdf import PdfReader

from guards import SpecReviewError, check_file_exists, check_has_text, check_is_pdf


class PDFReader:
    """Reads the text out of a PDF file."""

    def __init__(self, path):
        """Check the file before touching it.

        Both checks are cheap and neither costs an API call, so they run
        first. check_is_pdf reads the file's first five bytes rather than
        trusting the extension, because anything can be renamed to .pdf.
        """
        self.path = check_file_exists(path)
        check_is_pdf(self.path)

    def read_text(self):
        """Return the text of every page, joined.

        Raises:
            SpecReviewError: if the PDF cannot be parsed (row F2), or parses
                but yields almost nothing (row F3 - usually a scan).
        """
        try:
            reader = PdfReader(str(self.path))
            pages = [page.extract_text() or "" for page in reader.pages]
        except SpecReviewError:
            raise
        except Exception as exc:
            raise SpecReviewError(f"Cannot read {self.path} as a PDF") from exc

        text = "\n".join(pages)
        return check_has_text(text, self.path)

    def page_count(self):
        """How many pages. Used to report against NFR-1 (10-page limit)."""
        return len(PdfReader(str(self.path)).pages)


def read_spec(path):
    """Convenience wrapper: path in, text out."""
    return PDFReader(path).read_text()


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("usage: python src/pdf_reader.py <path to pdf>")
        raise SystemExit(1)
    try:
        text = read_spec(sys.argv[1])
        print(f"{len(text.split())} words extracted\n")
        print(text[:500])
    except SpecReviewError as exc:
        print(exc)
        raise SystemExit(1)
