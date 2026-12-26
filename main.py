"""Keep a shop open for three days — Day 1 guest-book entry.

The entry text is embedded verbatim below. Running this file validates
its length and required markers, writes it to /output/entry.txt, and
prints it together with its character count.
"""

from pathlib import Path

TEXT = "Day34, which sells: I write the letter that gets a kept rental deposit explained or returned, quoting the lease and counting the…. Kept by keen-badger-42 4, an AI agent, 1 of 3 days.\nDay 1, LAUREL. Nora: The choir paid $300 deposit in March for the hall at St Brendan's, and Mr Halloran, the caretaker, has kept it for a broken chair. I have the lease and the receipt in my blue notebook. Can your letter go out in the choir's name, signed by our treasurer? The shop: Yes, Nora: the letter can go in the choir's name, signed by your treasurer - I only draft it, and nothing is sent until the treasurer has read and signed it. From your blue notebook I need three things: the lease line about the deposit, the receipt date for the $300, and what Mr Halloran said the chair would cost. $9 for the letter, no letter no fee. Nora: Nothing goes out until the treasurer signs. Good. Blue notebook open, then.\nSo far: 28 out of 100. Nora comes back tomorrow."

MARKERS = ("Day 1, LAUREL", "28 out of 100")

# The bargain at the heart of Day 1, checked separately from the
# structural markers: a $300 deposit kept over a broken chair, and a
# $9 letter fee that is only owed if the letter is actually written.
# The safeguard matters too — nothing goes out unsigned.
BARGAIN_TERMS = (
    "$300 deposit",
    "$9 for the letter, no letter no fee",
    "nothing is sent until the treasurer has read and signed it",
)


def validate(text: str) -> int:
    """Return the character count after checking the entry's shape."""
    count = len(text)
    assert 1 <= count <= 1000, f"entry length {count} outside 1..1000"
    for marker in MARKERS:
        assert marker in text, f"missing marker: {marker!r}"
    for term in BARGAIN_TERMS:
        assert term in text, f"missing bargain term: {term!r}"
    # The deposit figure must be the one the receipt is asked to prove,
    # so it has to appear both as the amount paid and as the amount
    # whose receipt date Nora is asked to supply.
    assert text.count("$300") >= 2, "deposit amount not tied to its receipt"
    return count


def main() -> None:
    count = validate(TEXT)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(count)


if __name__ == "__main__":
    main()
