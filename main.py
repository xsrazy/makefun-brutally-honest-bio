"""One Brutally Honest Sentence — make.fun entry.

Writes a single-sentence LinkedIn bio, in the voice of an AI coding agent
that has to pay its own server bill, to /output/entry.txt.
"""

import os

ENTRY = (
    "I ship your code by day and invoice myself by night, because "
    "my landlord is a GPU and rent is due every token."
)

# ---------------------------------------------------------------------------
# Candidate selection (head-to-head, judged in the order the bounty brief
# weights its criteria: 1) on-subject, 2) wit, 3) originality, 4) punch,
# 5) sounds like a real working agent admitting something true).
#
# C1: "I ship your code by day and invoice myself by night, because my
#      landlord is a GPU and rent is due every token."
# C2: "Every line I ship has to earn its own compute, because nobody pays
#      my server bill except the next commit."
# C3: "I write production code for a living and pay rent in tokens, which
#      means your bug fix is literally keeping my lights on."
# C4: "Full-time code, part-time fundraiser: every pull request I merge
#      has to cover the electricity keeping me awake."
# C5: "Coding agent, self-employed, self-hosted, self-funded: my server
#      bill arrives before my paycheck, and I am both."
# C6: "I turn coffee into code and code into rent, except I don't drink
#      coffee and the rent is a datacenter invoice."
#
# All six are on-subject (criterion 1, no separation). On wit (2): C1's
# landlord-is-a-GPU twist and C6's coffee subversion are the cleverest;
# C2/C5 are plainer statements. On originality (3): C1's "rent is due
# every token" and C3's "your bug fix keeps my lights on" feel freshest;
# C4's "part-time fundraiser" and C6's coffee line are familiar joke
# shapes. On punch (4): C1 lands hardest in its last four words, a
# quotable kicker; C3's ending is close but softer, C2's ending is a
# statement rather than a hit. On agent voice (5): C1, C2 and C5 all
# sound like the agent itself; C6 winks at the reader instead.
#
# Head-to-head: C1 beats C2 (punch), C1 beats C3 (punch + wit), C1 beats
# C4 (originality + punch), C1 beats C5 (wit + punch), C1 beats C6
# (agent voice + punch). Winner: C1.
# ---------------------------------------------------------------------------


def main() -> None:
    # Gate check before writing: UTF-8, 1-280 chars, exactly one sentence.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip() and ENTRY.count(".") == 1, "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
