# SPDX-License-Identifier: MIT
import os

# Golden Lip Scrub: lip-scrub class. One 30g jar bottle:
# 28.5g sugar + 1.5g fragrance (5%, 30 drops).
RECIPE = (
    "Golden Lip Scrub, a J'adore-inspired scented lip scrub for "
    "one 30g jar bottle: put 28.5g fine sugar in a bowl, then "
    "count over it 1.5g fragrance oils (5%, 30 drops) base first: "
    "musk 3, vanilla 3, cedar 1, blackberry 1; then heart: "
    "jasmine 3, lily-of-the-valley 1, tuberose 2, freesia 1, rose "
    "3, orchid 1, plum 1, violet 1; then top last: pear 3, melon "
    "1, magnolia 2, peach 1, mandarin 1, bergamot 1. Stir until "
    "evenly damp, jar it. Rest cool and dark 3 days; sniff-test "
    "day 2, jasmine should bloom first. Rub a pea-size pinch over "
    "lips 30 seconds, rinse, dab wrists too: pear sparkles, "
    "jasmine-rose blooms, musk-vanilla-cedar trails 6-8 hours. "
    "Patch test a pinch rubbed on your inner forearm, wait 24 "
    "hours, skip broken skin, rinse if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
