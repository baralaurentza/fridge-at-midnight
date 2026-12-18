"""One Line: The Fridge at Midnight.

Brief, in the judge's order:
1. The funniest one-sentence take on opening the fridge at midnight.
2. Up to 280 characters, one sentence only, no list.
3. A specific image or detail, not a generic leftovers-are-scary line.
4. No multi-sentence story; the punch must land inside the sentence.
Gate: /output/entry.txt, UTF-8, one line within the character cap.

Tournament notes (comedy-writer + one-liner-tournament skills):
- "The fridge light interrogated me and I confessed to the cheese"
  -- interrogation frame is stock and the confession has no stakes.
- "At midnight the fridge shows you everything except a plan"
  -- clean, but abstract; the brief asks for a specific image.
- "I opened the fridge for water and left with a pickle and regrets"
  -- relatable, yet the pickle-and-regrets pairing is well worn.
- "The leftovers held a meeting and voted me the problem"
  -- personification without a concrete midnight detail to anchor it.
- Winner below: the cold slice eaten standing up, lit like a stage,
  with the door alarm as the only witness that judges the performance.
- Specifics do the work: bare feet, cold tile, one slice, no plate.
- Revision pass: cut the plate clause so the alarm lands as the
  final beat, and keep the whole line well under the 280 cap.
"""

LINE = (
    "At midnight I ate cold pizza barefoot on the tile, lit by the "
    "fridge like a stage, until the door alarm applauded in beeps "
    "and I took a bow to the pickles."
)


def main() -> None:
    """Write the single entry line to the harness output path."""
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
