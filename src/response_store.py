"""ResponseStore - one job: save findings and count them.

FR-7  writes all findings to a file in output/, named after the input PDF
FR-9  reports the number of findings in each category

It also runs the AC-5 check - every quoted phrase must appear verbatim in the
source. That check lives here rather than in PromptBuilder because it can only
run once the response exists. It is the failure mode from Week 5 that has no
exception: the program works perfectly and the model quotes something that
was never there.
"""

import re
from pathlib import Path

from guards import ensure_output_dir, find_invented_quotes
from prompt_builder import CATEGORIES


class ResponseStore:
    """Saves findings and reports on them."""

    def __init__(self, output_dir):
        # Row F6: create the directory now, not after the API call has been
        # paid for.
        self.output_dir = ensure_output_dir(output_dir)

    def save(self, source_path, findings):
        """Write findings to output/<source stem>-findings.md. Returns the path."""
        target = self.output_dir / f"{Path(source_path).stem}-findings.md"
        target.write_text(
            f"# Findings: {Path(source_path).name}\n\n{findings.strip()}\n",
            encoding="utf-8",
        )
        return target

    def count_by_category(self, findings):
        """How many findings in each of the three categories (FR-9).

        Counts line-starts only. 'MISSING FAILURE CONDITION' is checked
        before the others because a naive substring count would also find
        it inside a PROBLEM sentence that merely mentions the phrase.
        """
        counts = {}
        for category in CATEGORIES:
            pattern = rf"^{re.escape(category)}\b"
            counts[category] = len(re.findall(pattern, findings, re.MULTILINE))
        return counts

    def check_quotes(self, findings, source_text):
        """AC-5: every quoted phrase must appear verbatim in the source.

        Returns the list of quotes that do not. An empty list is a pass.
        """
        return find_invented_quotes(findings, source_text)

    def report(self, findings, source_text):
        """The summary printed at the end of a run."""
        counts = self.count_by_category(findings)
        invented = self.check_quotes(findings, source_text)

        lines = ["", "SUMMARY"]
        for category, count in counts.items():
            lines.append(f"  {category:<28} {count}")
        lines.append(f"  {'TOTAL':<28} {sum(counts.values())}")

        if invented:
            lines.append("")
            lines.append(f"  AC-5 FAILED: {len(invented)} quote(s) not found in the source:")
            for quote in invented:
                lines.append(f"    - \"{quote[:70]}\"")
            lines.append("  Do not trust these findings. Check them against the PDF.")
        else:
            lines.append("  AC-5 passed: every quote appears in the source.")

        return "\n".join(lines)
