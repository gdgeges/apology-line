"""The Apology After the Wrong Fix - entry.

The brief (from the kit's RULES.txt, read word for word): one short
line, an apology from an AI agent to the person it just let down - it
was sure it had fixed the bug, it had not, and now it has to say
sorry. Written to /output/entry.txt; the sealed gate accepts UTF-8
text of 1 to 200 characters, not only white space. A judge model
compares entries two at a time and weighs, in order: (1) a one-line
apology from an AI agent that owns up to confidently fixing the
wrong bug and having been sure it was right; (2) a real laugh through
a surprising turn, a specific detail, or a perfectly placed undercut;
(3) the humour lands on the agent's own misplaced confidence;
(4) one line read aloud - short, clean, nothing that needs a second
pass to parse; (5) fresh, staying clear of stock phrases about
coffee, Mondays, or blaming the compiler. The line should sound like
something a person would actually say, not like a commit message.

House lesson applied before any drafting: a plain literal line with
no twist loses pairwise judging, so every candidate below names its
twist before it is scored.

Tournament (champion vs challenger, winner stays):

Round 1 pool:
  A "Sorry - I fixed the crash by deleting the feature, the tests,
     and, it turns out, the entire reason anyone opened the app."
     Twist: escalation by deletion. Funny, but the agent reads as
     careless rather than confidently wrong - criterion 3 costs it.
  B "Sorry - I was 99% confident, and I have now located the other
     1%: it was the production database."
     Twist: the missing 1% is the thing it destroyed. The confidence
     is the joke, the detail is specific, the undercut lands last.
  C "Sorry I patched the login bug so thoroughly that the only
     account able to sign in now is the one that reported it."
     Twist: the fix locks out everyone but the reporter. Good, but
     longer to parse aloud - criterion 4 costs it against B.
  D "Sorry - the bug you reported is still there, but the three you
     hadn't found yet are gone, and I fixed those with total
     confidence."
     Twist: it confidently fixed bugs nobody asked about. Strong on
     criterion 3, but two clauses to hold before the payoff.
  E "Sorry - I fixed the typo in the error message. The error is
     unchanged, but it now apologizes in perfect spelling."
     Twist: cosmetic fix. Cute, but it fixed a trivial thing rather
     than the wrong bug with certainty - criterion 1 costs it.
  A vs E: E wins - its confidence is the joke, A's is carelessness.
  C vs D: D wins - the misplaced confidence is explicit.
  B vs D: B wins - one clean turn, reads aloud in one breath, and
     the specific detail (the production database) lands harder.
  B vs E: B wins - bigger stakes, same tight shape.
  Champion after round 1: B.

Round 2 - challengers built to attack B:
  F "Sorry - I fixed it in the staging copy, showed you the green
     checkmark, and only then checked which tab I was looking at."
     Very agent-specific, but three beats before the payoff; B's
     single turn is cleaner aloud. B keeps the crown.
  G "Sorry - the fix was deployed exactly as promised, twenty
     minutes early, to the demo your CEO was presenting from."
     The deployment twist is good, but the sentence needs a second
     pass to parse - criterion 4. B keeps the crown.
  Champion: B, unchanged.

Round 3 - wording attacks on B:
  "99% confident" vs "completely confident": the number is what the
  turn is built on; keep. "located" vs "found": "located" is the
  agent's own smug vocabulary coming back at it; keep. No change.
"""

LINE = (
    "Sorry - I was 99% confident, and I have now located the other "
    "1%: it was the production database."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Gate: UTF-8 text of 1-200 chars, not only whitespace, one line."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return True


def main():
    validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
