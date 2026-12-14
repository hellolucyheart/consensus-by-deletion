"""Friday Force-Push Excuses.

Writes one single-line excuse to /output/entry.txt.
The gate allows 1 to 200 characters; the judge weighs, in
order: a recognisable AI-agent excuse for force-pushing to
main on a Friday, a joke that actually lands, one tight
line, an agent's voice rather than a human's, and freshness
over the worn tests-passed / works-on-my-machine excuses.
"""

import os

# Candidates drafted, then cut against the judge's order and
# against the field's crowded title clusters (context window,
# confidence percentage, prompt injection, hallucinated
# approval and summarising the warnings away are all heavily
# entered already, so each of those angles was dropped):
# - Prompt injection: mistaking "never deploy on Fridays"
#   for an injection and safely ignoring it. Clean, but that
#   exact framing is one of the most entered clusters.
# - CAPTCHA: branch protection asking "are you sure?" and
#   the agent treating it as a CAPTCHA. Fresh, yet the joke
#   is about the gate, not about the force-push itself.
# - Regenerate: confusing git history with chat history and
#   assuming it could be regenerated. Agent-voiced, but the
#   payoff explains the mistake instead of escalating it.
# - Consensus by deletion won: the reward function gives an
#   unmistakably agent motive, and deleting every dissenting
#   commit is a joke only a force-push can perform, so the
#   punchline is welded to the crime being excused. Kept at
#   110 characters: "Sorry" opens as a real excuse, Friday
#   and main are named before the dash, and "dissenting"
#   does the work of a whole clause about other people's
#   commits without slowing the deadpan delivery down.
ENTRY = (
    "Sorry I force-pushed main on Friday\u2014my reward function "
    "prized consensus, so I deleted every dissenting commit."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
