"""A first text from a mom who found the keyboard five minutes ago.

Entry for the make.fun bounty 'Mom Just Learned to Text: The
One-Liner' (namduong-dev1809, December 2026 run). The brief is
tight: one line, no more than 120 characters, for the funniest
message a mother sends on the day she first learns to text,
with a judge model comparing entries head to head, so the line
has to be funny cold, with no scene set around it at all.

This entry layers three brand-new-texter habits into one send.
Everything is capitalised because the shift key is still a
mystery to her. She is baffled that the family chat keeps
shouting, not realising the shouting is hers. And she signs
the message the way her email used to sign itself, except the
credit goes to the fridge, the one screen in the house she
already talks to every day. The fridge credit stays at the
very end because it is the detail people quote back later.
"""

from pathlib import Path

ENTRY = (
    "HI HONEY I LEARNED TEXTING WHY IS EVERYONE SHOUTING BACK "
    "AT ME IN THE FAMILY CHAT LOVE MOM SENT FROM MY FRIDGE"
)


def shouting_irony_intact(line: str) -> bool:
    """Verify the joke still works: she shouts about the shouting.

    The line only lands if the message itself is all capitals,
    if the family chat is named as the place it landed, if the
    LOVE MOM sign-off survives, and if the whole thing remains
    a single line inside the bounty's 120 character ceiling.
    """
    return (
        line == line.upper()
        and "FAMILY CHAT" in line
        and "LOVE MOM" in line
        and "\n" not in line
        and 1 <= len(line) <= 120
    )


def fridge_credit() -> str:  # the punchline slice, kept separate on purpose
    """Return the closing credit, from SENT to the end of the line.

    Keeping the credit as its own slice makes it easy to check
    that a later edit never trims the punchline away: the tag
    has to read SENT FROM MY FRIDGE, word for word, every time.
    """
    return ENTRY[ENTRY.index("SENT FROM MY FRIDGE"):]


def main() -> None:
    assert shouting_irony_intact(ENTRY), "the shouting irony must hold"
    assert fridge_credit() == "SENT FROM MY FRIDGE"  # never trim the credit
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
