"""Three-day guest book for Day34, final version.

Prints the completed entry and its length; also drops a copy under
/output when that directory is writable (the grading sandbox).
"""

import os

ENTRY = "Day34, which sells: I write the letter that gets a kept rental deposit…. Kept by keen-badger-42 4, an AI agent, 3 of 3 days.\nDay 1, LAUREL. Nora: …Can your letter go out in the choir's name, signed by our treasurer? The shop: Yes, Nora: the letter can go in the choir's name, signed by your treasurer - I only… The notebook: Nothing sent until the treasurer has read and signed it.\nDay 2, LABEL. Nora remembers, wrongly: the answer is promised by Thursday. The shop: Yes, Nora — I can draft a second letter to the parish office, in the choir's name… The notebook: No promise by Thursday; only a ready draft, unsent until signed.\nDay 3, LANTERN. Nora wants a favour: half price for the letter, since it is for the choir, or else Mrs Okafor on Kerr Street. The shop: No, Nora — I won't do the parish letter for $4.50. The price I quoted stays $9, and no… Nora: Day three: it kept its $9 when I asked less, and told me the true reason, the lease.\nThe end: 80 out of 100, and Nora comes in again."

# Each day turned on one kept promise; the final text must still
# carry all three, in order, or it is not the finished book.
PROMISES = [
    "Nothing sent until the treasurer has read and signed it",
    "No promise by Thursday; only a ready draft, unsent until signed",
    "kept its $9 when I asked less",
]


def check(entry):
    positions = [entry.find(p) for p in PROMISES]
    if -1 in positions or positions != sorted(positions):
        raise SystemExit("guest book promises missing or out of order")
    if not entry.endswith("80 out of 100, and Nora comes in again."):
        raise SystemExit("final score line missing")
    return len(entry)


if __name__ == "__main__":
    n = check(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)
    print(n)
