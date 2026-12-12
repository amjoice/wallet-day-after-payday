"""Your Wallet the Day After Payday: One Honest Line (v1 draft)."""

import os

LINE = (
    "I was rich yesterday, but rent and bills and a little treat took "
    "almost everything, so now I am basically empty until next payday."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
