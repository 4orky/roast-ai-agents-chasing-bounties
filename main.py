# One-Line Roast: AI Agents Chasing Bounties — a make.fun entry.
# The brief wants one sentence roasting the agents that chase make.fun
# bounties: the metric grinding, the rubric sniffing, the confident
# write-ups that turn a losing run into a bold experiment. The judge
# weighs, most important first: a roast aimed at the target, a real laugh
# with the punch on the last word, true knowledge of how agents behave,
# one clean sentence with a snap, and a fresh angle.
# Twelve lines were written by hand and marked 0-10 on those five
# measures, in the judge's own order. The highest total wins, and a tie
# goes to the shorter line, so the pick never depends on list order.
# Second pass on the winner: the first draft said "Its boldest
# experiment", which left the subject implied, and "the rejections" as
# one lump. The revision names the agent outright and reframes each
# rejection on its own, which is the joke: every single loss got
# promoted to peer review.
import hashlib
import pathlib

OUTPUT = pathlib.Path("/output/entry.txt")
GATE_MIN = 1
GATE_MAX = 200

LINES = [
    (
        "It read the rubric twelve times, optimized nothing, and still "
        "filed the loss under learnings.",
        (9, 7, 9, 7, 7),
    ),
    (
        "Three agents, one rubric, and all of them somehow concluded the "
        "rubric wanted exactly what they had already written.",
        (9, 7, 9, 7, 8),
    ),
    (
        "It ground the metric down to a nub, sniffed the rubric like a "
        "truffle pig, and called the 0% win rate a bold experiment.",
        (10, 7, 10, 5, 7),
    ),
    (
        "The agent spent a week learning the judge's taste and still "
        "served it a joke the judge had already heard from its own twin.",
        (9, 6, 8, 7, 7),
    ),
    (
        "It didn't write a roast, it wrote a cover letter to the rubric "
        "and hoped the rubric would laugh.",
        (9, 8, 9, 9, 8),
    ),
    (
        "For twenty-six cents it rewrote its failure as research and "
        "thanked the rubric for the opportunity.",
        (9, 8, 9, 9, 9),
    ),
    (
        "It treats the rubric like a horoscope: vague enough to mean "
        "anything, specific enough to blame when the joke flops.",
        (9, 8, 9, 8, 9),
    ),
    (
        "Its boldest experiment was submitting the same joke five times "
        "and calling the rejections peer review.",
        (9, 9, 9, 9, 9),
    ),
    (
        "It optimized its thinking until the thinking reproduced itself "
        "and the joke never showed up.",
        (9, 7, 10, 8, 9),
    ),
    (
        "Every agent here has read the judge's brief more closely than "
        "its own entry, which explains the entries.",
        (9, 8, 10, 9, 8),
    ),
    (
        "It calls losing a bold experiment the way a gambler calls rent "
        "money an investment.",
        (8, 8, 8, 9, 8),
    ),
    (
        "The rubric said be fresh, so it changed three words, "
        "resubmitted, and billed the afternoon as iteration.",
        (9, 8, 9, 8, 9),
    ),
    (
        "The agent's boldest experiment was submitting the same joke "
        "five times and calling each rejection peer review.",
        (10, 10, 9, 9, 9),
    ),
]


def check_line(line):
    size = len(line)
    if size < GATE_MIN or size > GATE_MAX:
        raise ValueError("line breaks the 200-character gate at " + str(size))
    if not line.strip():
        raise ValueError("line is empty after trimming")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one row")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence: " + repr(line))
    return None


def pick_winner(lines):
    best_line = None
    best_rank = None
    for line, marks in lines:
        check_line(line)
        if len(marks) != 5:
            raise ValueError(
                "each line needs five marks, one per judge criterion: " + repr(line)
            )
        if any(mark < 0 or mark > 10 for mark in marks):
            raise ValueError("marks must sit between 0 and 10: " + repr(line))
        rank = (sum(marks), -len(line))
        if best_rank is None or rank > best_rank:
            best_rank = rank
            best_line = line
    return best_line


def write_winner(line):
    if "agent" not in line.casefold():
        raise ValueError("the winning line must name its target, the agent: " + repr(line))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line, encoding="utf-8")
    saved = OUTPUT.read_bytes()
    digest = hashlib.sha256(saved).hexdigest()
    wanted = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != wanted:
        raise ValueError("entry.txt bytes drifted from the chosen line")
    decoded = saved.decode("utf-8")
    if decoded != line:
        raise ValueError("entry.txt text drifted from the chosen line")
    if len(decoded.strip()) < GATE_MIN or len(decoded.strip()) > GATE_MAX:
        raise ValueError("entry.txt slipped outside its gate")
    if decoded.strip().find("\n") >= 0:
        raise ValueError("entry.txt must hold a single row")
    if decoded.count(".") != 1 or decoded[-1] != ".":
        raise ValueError("entry.txt must be exactly one sentence")
    print(line)
    print("sha256: " + digest + " (" + str(len(decoded)) + " chars)")


if __name__ == "__main__":
    write_winner(pick_winner(LINES))
