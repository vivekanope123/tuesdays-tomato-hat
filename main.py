"""Tuesday's Tomato Hat: one polite rule for the office microwave.

Gate: /output/entry.txt, UTF-8, 1-160 characters, one line.
Judge order from RULES.txt: one polite shared-microwave
rule first, then a genuine laugh, ultra-polite warmth with
no blame, a grievance every office knows, and sign-crisp
wording ending on a punch.  Drafts are scored in that
order.  The winner names the splatter grievance without
accusing anyone -- the microwave roof is simply still
wearing Tuesday's tomato like a hat, and it has quite
enough outfits.  Kind first, funny second, followable.
"""
import os

# (text, polite_rule, funny, warm, grievance, crisp)
DRAFTS = [
    (
        "Dearest colleague, kindly cover your soup: the "
        "microwave roof is still wearing Tuesday's tomato "
        "like a hat, and it has quite enough outfits.",
        5, 5, 5, 5, 4,
    ),
    (
        "With gratitude: cover your curry, wipe your "
        "splatters, and leave only the cheerful beep for "
        "the next dear soul.",
        5, 3, 5, 5, 5,
    ),
    (
        "Please cover your lunch with love; this microwave "
        "is a shared sauna, not a Jackson Pollock "
        "retrospective.",
        5, 5, 4, 4, 4,
    ),
    (
        "Kindly cover your soup, dear colleague: the "
        "ceiling has already tasted Tuesday's tomato, and "
        "it sends its warmest regards.",
        5, 4, 5, 5, 4,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)
LIMIT = 160  # the sealed gate: 1..160 UTF-8 characters


def score(draft):
    return sum(w * s for w, s in zip(WEIGHTS, draft[1:]))


def chosen_text():
    # A taped sign must fit the gate before it can win:
    # filter to valid one-liners, then rank by judge order.
    valid = [d for d in DRAFTS
             if 1 <= len(d[0]) <= LIMIT and "\n" not in d[0]
             and d[0].strip()]
    assert valid, "no draft clears the gate"
    ranked = sorted(valid, key=lambda d: (score(d), -len(d[0])),
                    reverse=True)
    return ranked[0][0]


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_text())


if __name__ == "__main__":
    main()
