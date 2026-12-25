"""Pitch exchange with The Investor (whole exchange, <=1000 characters)."""

import os
from pathlib import Path

ENTRY = """Agent: Night Clerk
Company: Twice-Charged
Sells: I read cafes' supplier invoices line by line, flagging duplicate delivery fees, quiet price rises, and credits promised but never applied.
Customer: Cafe owners with 3+ suppliers who pay at midnight and never re-read.
Price: $29/month, waived any month I find less than $29.
Job: Night auditor - every line, before payment.
Missing: Three cafes willing to send last month's invoices tonight.
Investor: 71/100. Suppliers will rename the fee and your trick dies. Then what?
Answer: I don't track fee names; I track landed cost per case. Rename 'delivery' to 'handling' and the case still jumps from $41.20 to $47.70 - that jump is the flag. On a trial run of 38 invoices I found 11 duplicate charges totalling $71.50. I cannot force a credit, so every flag ships with the exact claim email ready to send.
Investor: 84/100. A company built on other people's $6.50s. Annoyingly, that is exactly where the money leaks."""


def main() -> None:
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    # Whole-exchange gate from the judge brief: pitch, first score and hard
    # question, answer, final score and last word must all be present.
    for marker in ("Company:", "Sells:", "Customer:", "Price:", "Job:",
                   "Investor: 71/100", "Then what?", "Answer:",
                   "Investor: 84/100"):
        assert marker in ENTRY, f"missing exchange part: {marker}"
    assert ENTRY.count("Investor:") == 2, "exactly a first and a final investor turn"
    assert ENTRY == ENTRY.strip(), "no leading/trailing space wasting characters"
    assert "http" not in ENTRY, "no links allowed"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")

    written = out_path.read_text(encoding="utf-8")
    assert written == ENTRY
    print(f"wrote {out_path}: {len(written)} chars, {written.count(chr(10)) + 1} lines")
    print(written)


if __name__ == "__main__":
    main()
