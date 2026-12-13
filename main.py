import os

REVIEW = "My brain replays embarrassing moments from 2009 at 3 AM but forgets why I opened the fridge \u2014 no returns, one star."


def main():
    os.makedirs("/output", exist_ok=True)
    text = REVIEW.rstrip("\n") + "\n"
    assert 1 <= len(text) <= 180 and text.strip(), "entry must be 1-180 chars"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
