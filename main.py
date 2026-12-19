import os

# Grandma's funniest one-liner: one text, at most 120 characters.
# Voice notes: sweet opening, gentle guilt, food as leverage,
# a little technology confusion, and she always signs her texts.
LINE = (
    "Sweetie, I told Siri to call my favorite grandchild "
    "and she called your cousin. Prove her wrong Sunday. Love, Grandma"
)


def main():
    # The gate allows 1 to 120 characters; keep her text inside it.
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
