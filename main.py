"""The honest restart popup, in one line.

The joke lands in three beats. First, the popup confesses it has been
counting: your essay is due in 14 minutes and the update takes 15, so
it wins by exactly one minute -- the smallest possible margin, which
is what makes it sting. Second, it itemises the damage with a census
of your tabs -- 40 open, 0 saved -- so the loss is concrete instead of
abstract. Third, it offers two buttons, and the second one is honest
about itself: "Pretend later" admits the snooze was never real. The
popup is not sorry; it did the maths and chose now.
"""

LINE = (
    "Restart required: your essay is due in 14 minutes, this update "
    "takes 15, and I counted your tabs: 40 open, 0 saved. "
    "[Restart now] [Pretend later]"
)

assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
assert "\n" not in LINE, "entry must be a single line"
assert LINE.strip(), "entry must not be only whitespace"

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")
