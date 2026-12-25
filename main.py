import os

LINE = (
    "Ho ho, sorry, Mia \u2014 the elves unionized at 12:04 a.m. and swapped "
    "every label, so your dollhouse went to Tank, a 6-foot biker. "
    "Tank loves it."
)

assert 1 <= len(LINE) <= 200


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
