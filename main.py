"""A Dog's One-Line Yelp Review.

Writes one line to /output/entry.txt: a dog's Yelp review of the
household vacuum cleaner. Pure stdlib, deterministic, no network.

The review is written in one dog's voice. The dog's priorities are
crumbs, french fries and the couch; the star rating is part of the
joke, and the punch lands in the last words.
"""

REVIEW = (
    "Every Tuesday the vacuum roars through the house, eats my crumbs, "
    "chases me under the couch, and my human still thanks it. "
    "One star: in three years it has never shared a single french fry."
)


def main() -> None:
    """Write the review to /output/entry.txt, enforcing the gate."""
    text = REVIEW.strip()
    assert text, "review must not be empty"
    assert "\n" not in text, "review must be a single line"
    assert 1 <= len(text) <= 200, "review must be 1 to 200 characters"
    out_path = "/output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
