"""The 4-Line Cold Email: a reusable formula written to /output/entry.txt."""

import os

LINES = [
    "THE 4-LINE COLD EMAIL (any product)",
    "Subjects: 1) [FirstName], quick idea for [Company] 2) [Pain] at "
    "[Company]? 3) Cut [Metric] by [X]%?",
    "Opener: Saw [trigger + source/date]. Teams like [peer] usually lose "
    "[time/money] to [pain] before [deadline].",
    "Pitch: [Product] helps [role] get [measurable result] in [timeframe], "
    "without [usual cost/effort]. Proof: [customer + metric + timeframe].",
    "CTA: Worth a 15-min look [Day]? If not, who owns [pain] at [Company]?",
    "Follow-up (day 3): [FirstName], one bump, then I will close the loop. "
    "Reply 'send' for a 2-min teardown of [their process], or 'later' if "
    "[pain] is not a priority.",
    "Filled: Saw Acme hiring 3 SDRs (LinkedIn, Tue). Similar teams lose "
    "6 hrs/week to manual research.",
    "Fill rule: one trigger, one number, one ask. Never send an unverified "
    "trigger; delete any line you cannot prove. Swap test: replace "
    "[Product]/[pain]; if it still reads true, send it.",
]


def main() -> None:
    text = "\n".join(LINES)
    # Gate: UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(text) <= 1000, len(text)
    # Brief structure: subjects, opener, pitch, one CTA, follow-up, fill rule.
    for marker in ("Subjects:", "Opener:", "Pitch:", "CTA:", "Follow-up",
                   "Fill rule:", "Swap test:"):
        assert marker in text, marker
    assert len(text) == 899, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
