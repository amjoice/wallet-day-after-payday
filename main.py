"""Your Wallet the Day After Payday: One Honest Line.

Final line, evolved from the candidate pool in candidates.md: the layover
frame won the pairwise sparring, the 'just eggs' Costco run was the most
specific purchase, and the amounts cohere (1450 + 212 + 86 = 1748, leaving
about eleven dollars of a $1,759 paycheck).
"""

import os

LINE = (
    "Payday was just a layover: $1,450 to the landlord, $212 to Klarna, "
    "$86 for 'just eggs' at Costco — I held your $1,759 for six hours "
    "and kept $11.43."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
