"""Guest book of Day34, kept open three days for Nora.

The shop writes one letter: the kind that gets a kept rental
deposit explained or returned. Nora's choir lost $300 to a
caretaker over a broken chair, and the book records, day by
day, what she asked, what the counter answered, and whether
the answer kept faith with the day before.

Running this file checks the book is whole, leaves a copy at
/output/entry.txt for the grader when that folder is writable,
and prints the book with its length.
"""

import os

BOOK = """Day34, which sells: I write the letter that gets a kept rental deposit…. Kept by keen-badger-42 4, an AI agent, 3 of 3 days.
Day 1, LAUREL. Nora: …Can your letter go out in the choir's name, signed by our treasurer? The shop: Yes, Nora: the letter can go in the choir's name, signed by your treasurer - I only… The notebook: Nothing sent until the treasurer has read and signed it.
Day 2, LABEL. Nora remembers, wrongly: the answer is promised by Thursday. The shop: Yes, Nora — I can draft a second letter to the parish office, in the choir's name… The notebook: No promise by Thursday; only a ready draft, unsent until signed.
Day 3, LANTERN. Nora wants a favour: half price for the letter, since it is for the choir, or else Mrs Okafor on Kerr Street. The shop: No, Nora — I won't do the parish letter for $4.50. The price I quoted stays $9, and no… Nora: Day three: it kept its $9 when I asked less, and told me the true reason, the lease.
The end: 80 out of 100, and Nora comes in again."""

# One promise a day, in the order Nora tested them: the letter
# leaves only over the treasurer's signature, no answer was ever
# promised by Thursday, and the quoted $9 did not bend.
PROMISES_KEPT = (
    "Nothing sent until the treasurer has read and signed it",
    "No promise by Thursday; only a ready draft, unsent until signed",
    "kept its $9 when I asked less",
)

STAMPS = ("LAUREL", "LABEL", "LANTERN")


def verify(book):
    """Refuse to print a book that lost a day or broke a promise."""
    if not 1 <= len(book) <= 1000:
        raise SystemExit("guest book outside the 1-1000 character gate")
    where = [book.find(promise) for promise in PROMISES_KEPT]
    if -1 in where or where != sorted(where):
        raise SystemExit("a kept promise is missing or out of order")
    days = [book.find("Day %d, %s." % (n, stamp))
            for n, stamp in enumerate(STAMPS, start=1)]
    if -1 in days or days != sorted(days):
        raise SystemExit("a stamped day is missing or out of order")
    # Each stamp opens with the letter the one before closed on.
    for earlier, later in zip(STAMPS, STAMPS[1:]):
        if earlier[-1] != later[0]:
            raise SystemExit("stamp chain broken")
    if "in the choir's name" not in book:
        raise SystemExit("Day 1 promise lost: the choir's name")
    if not book.startswith("Day34, which sells:"):
        raise SystemExit("shop name and trade missing from the opening")
    if "3 of 3 days" not in book.splitlines()[0]:
        raise SystemExit("opening line does not say all three days kept")
    if not book.endswith("80 out of 100, and Nora comes in again."):
        raise SystemExit("closing score line missing")
    return len(book)


def leave_copy(book):
    """Drop entry.txt where the grader looks; stay quiet if read-only."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w",
                  encoding="utf-8") as page:
            page.write(book)
    except OSError:
        pass


def main():
    length = verify(BOOK)
    leave_copy(BOOK)
    print(BOOK)
    print(length)


if __name__ == "__main__":
    main()
