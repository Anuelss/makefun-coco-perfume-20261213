"""Write one short DIY perfume recipe to /output/entry.txt.

Pure Python stdlib. The blend is an original, inspired-by roller perfume
built from the public note pyramid: citrus on top, a rosy fruity heart,
and a warm patchouli base. It is not the commercial formula.
"""

from pathlib import Path

ENTRY = """Mademoiselle at the Market — 10 ml roller

You need: a clean 10 ml roller bottle, jojoba or fractionated coconut oil, and fragrance/essential oils below (use bergamot FCF, the skin-safer kind).

Build it upside down, base first, so the heavy notes anchor the rest:
1. Base: 2 drops patchouli, 1 vetiver, 2 vanilla, 2 white musk.
2. Heart: 3 drops May rose, 2 jasmine, 2 lychee — the lychee is my twist, a bright fruit-stall sparkle between the two flowers.
3. Top: 3 drops Sicilian (sweet) orange, 2 bergamot FCF.
4. Fill to the shoulder with carrier oil, cap, and roll between your palms for a minute. Rest overnight, shake once, and wear.

Patch-test on your wrist first; keep off broken skin and out of sun until dry. Too rosy? Next bottle, swap 1 rose drop for orange.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")

    # Read back and verify exactly what the grader will see.
    written = out.read_text(encoding="utf-8")
    assert written == text
    assert written.strip(), "entry must not be only white space"
    assert 1 <= len(written) <= 800
    lowered = written.lower()
    for note in (
        "orange", "bergamot", "may rose", "jasmine", "lychee",
        "patchouli", "vetiver", "vanilla", "white musk",
    ):
        assert note in lowered, f"missing public note: {note}"
    print(f"wrote {out} ({len(written)} chars), read-back verified")


if __name__ == "__main__":
    main()
