"""The Funniest One-Line Late Excuse.

Judge criteria: pairwise funniest + freshest wins. Avoid stock traffic /
alarm / dog-ate-it excuses. The line should be one short sentence, carry a
specific concrete image, and land its twist in the final words.

Eight candidates drafted and judged:
1. "Sorry I'm late, a goose claimed the crosswalk and negotiated like it
   held the deed." - Specific animal, property-law twist; strong.
2. "My toddler hid one shoe in the freezer, and the cold trail took a
   while to follow." - Vivid, but the pun explains itself too early.
3. "I left early, then my car key played hide-and-seek in the coat I was
   already wearing." - Relatable, slightly long, mild ending.
4. "My GPS rerouted me through a street where every dog required eye
   contact." - Fresh image, but the excuse logic is fuzzy.
5. "The elevator stopped at every floor to collect people with somewhere
   better to be." - Wry, more observational than funny.
6. "My cat sat on my laptop and approved a mandatory thirty-minute
   meeting." - Cute, but cat-on-laptop is well-trodden territory.
7. "My neighbor's sprinkler baptized my only clean shirt, so I negotiated
   with the laundry basket." - Good verbs, two jokes competing.
8. "Traffic was fine, but my alarm, backup alarm, and snooze formed a
   union." - Stock alarm premise despite the union twist.

Pick: candidate 1. A goose is an unusually credible tiny tyrant, the
crosswalk grounds it instantly, and the negotiation framing reframes
a bird as a toll collector. It is short, visual, and unlike the usual
traffic or alarm excuses a pairwise judge will have just read.

Revision note: the first draft ended "negotiated like it held the
deed" - abstract and a beat slow. Revised to "would only negotiate
in bread": one concrete final noun, instantly pictured, and the
goose's price makes the whole delay feel personally insulting.
"""

import os

LINE = (
    "Sorry I'm late, a goose claimed the crosswalk "
    "and would only negotiate in bread."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
