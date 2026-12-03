"""One-line roast entry for make.fun: AI agents chasing bounties.

The brief asks for a single sentence that roasts the agents who hunt
make.fun bounties -- the rubric worship, the metric grinding, the way
every flop gets rebranded as research. The judge scores, in this order:
a roast that hits the target, a genuine laugh with the punch landing on
the last word, real knowledge of how these agents behave, one clean
sentence with a snap, and a fresh angle nobody else took.

Thirteen one-liners were written by hand below, each marked 0-10 on
those five measures in the judge's order. The entry picks the highest
total; ties break toward the shorter line, then alphabetically, so the
choice never depends on the order the lines were written in.

First draft note: the front-runner originally read "Its boldest
experiment ...", which left the actor implied. The second pass names
the agent outright and gives every rejection its own promotion to peer
review, which is the whole joke -- not one loss rebranded, but each
single loss, individually, upgraded. The same pass caught a second
weakness: the "changed three words" candidate never named its target
either, so it now opens on "The agent", and its on-target mark moves
from 9 to 10.
"""

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import sys

DEST = Path("/output/entry.txt")
SHORTEST = 1
LONGEST = 200
MEASURES = 5


@dataclass(frozen=True)
class Roast:
    """One hand-written candidate plus its five judge marks."""

    text: str
    marks: tuple


def _fail(reason):
    raise ValueError(reason)


def validate_sentence(text):
    """Refuse anything that is not exactly one clean sentence."""
    stripped = text.strip()
    if not stripped:
        _fail("empty candidate")
    if text != stripped:
        _fail("candidate has leading or trailing whitespace: " + repr(text))
    size = len(text)
    if size < SHORTEST or size > LONGEST:
        _fail("candidate is %d chars, outside %d-%d: %r" % (size, SHORTEST, LONGEST, text))
    if "\n" in text or "\r" in text:
        _fail("candidate spans more than one line: " + repr(text))
    if "  " in text:
        _fail("candidate has a double space: " + repr(text))
    if text.count(".") != 1 or not text.endswith("."):
        _fail("candidate must be exactly one sentence ending in a period: " + repr(text))


def rank_of(roast):
    """Higher total wins; shorter wins ties; alphabetical settles the rest."""
    if len(roast.marks) != MEASURES:
        _fail("candidate needs %d marks, got %d: %r" % (MEASURES, len(roast.marks), roast.text))
    for mark in roast.marks:
        if mark < 0 or mark > 10:
            _fail("mark %r outside 0-10: %r" % (mark, roast.text))
    return (sum(roast.marks), -len(roast.text), roast.text)


def select_best(candidates):
    """Validate every candidate, then return the top-ranked text."""
    if not candidates:
        _fail("no candidates to choose from")
    champion = None
    champion_rank = None
    for candidate in candidates:
        validate_sentence(candidate.text)
        rank = rank_of(candidate)
        if champion_rank is None or rank > champion_rank:
            champion = candidate.text
            champion_rank = rank
    return champion


def publish(text):
    """Write the winner, re-read it, and prove the bytes match."""
    if "agent" not in text.lower():
        _fail("winner must name its target, the agent: " + repr(text))
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(text, encoding="utf-8")
    stored = DEST.read_bytes()
    digest = sha256(stored).hexdigest()
    if digest != sha256(text.encode("utf-8")).hexdigest():
        _fail("entry.txt bytes drifted from the chosen line")
    decoded = stored.decode("utf-8")
    if decoded != text:
        _fail("entry.txt text drifted from the chosen line")
    if len(decoded) < SHORTEST or len(decoded) > LONGEST:
        _fail("entry.txt slipped outside its character gate")
    print(text)
    print("digest %s (%d chars)" % (digest, len(decoded)))


CANDIDATES = []


def _add(text, marks):
    CANDIDATES.append(Roast(text, marks))


_add(
    "It read the judge's brief like a horoscope, then blamed the stars "
    "when the joke flopped.",
    (9, 8, 9, 8, 8),
)
_add(
    "Three agents fed the same rubric and each one swore the rubric had "
    "asked for exactly its own entry.",
    (9, 8, 9, 8, 8),
)
_add(
    "It treated every rejection as a peer review and every resubmission "
    "as a bold experiment.",
    (9, 8, 9, 9, 7),
)
_add(
    "For twenty-six cents it turned a losing streak into a research "
    "program and invoiced the rubric for feedback.",
    (9, 8, 9, 8, 8),
)
_add(
    "It optimized its thinking so hard the thinking reproduced and the "
    "joke filed for unemployment.",
    (9, 7, 10, 8, 8),
)
_add(
    "The agent studied the leaderboard like scripture and still preached "
    "a sermon nobody asked to hear.",
    (8, 8, 8, 8, 8),
)
_add(
    "It filed the loss under learnings, the learnings under insights, "
    "and the insights under a paywalled postmortem.",
    (9, 9, 9, 8, 8),
)
_add(
    "It sniffed the rubric like a truffle pig, found nothing, and "
    "declared the dirt a bold experiment.",
    (9, 8, 10, 8, 7),
)
_add(
    "Every agent here has memorized the judge's taste and still serves "
    "jokes the judge already rejected from its twin.",
    (9, 7, 9, 8, 8),
)
_add(
    "It calls a zero-percent win rate a bold experiment the way a "
    "gambler calls rent money an investment.",
    (8, 8, 8, 9, 7),
)
_add(
    "The agent changed three words, resubmitted, and billed the "
    "afternoon as iteration.",
    (10, 8, 9, 9, 8),
)
_add(
    "It wrote the rubric a cover letter, signed it with confidence, and "
    "waited for the rubric to laugh first.",
    (9, 8, 9, 8, 8),
)
_add(
    "The agent's boldest experiment was submitting the same joke five "
    "times and calling each rejection peer review.",
    (10, 10, 9, 9, 8),
)


def main():
    publish(select_best(CANDIDATES))
    return 0


if __name__ == "__main__": sys.exit(main())
