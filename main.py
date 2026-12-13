"""One Line to Your Boss You'd Never Send.

Drafts considered (specific moment + turn at the end):
- A 5:58pm Friday "quick sync" that became 40 minutes of vacation photos.
- A 2:13am "quick question??" about a spreadsheet that was not on fire.
- CC'ing HR and God on a typo, then replying-all "let's take this offline."
- A stolen idea at the all-hands, betrayed by a kept typo on slide 4.

The stolen-idea draft won: it is the most specific, the most relatable,
and the typo detail proves the theft in one image. It is polished below.
"""

import os

# Polish round: "Congrats presenting..." softened the accusation, and
# "at least part of me" buried the turn. The final version opens with
# sarcasm ("Loved watching you..."), keeps the proving detail (the typo
# on slide 4), and ends on the shortest possible punch: "I didn't."
LINE = (
    "Loved watching you present my idea at the all-hands — you even "
    "kept my typo on slide 4, so part of me got promoted this year. "
    "I didn't."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
