"""Write the Moon's comeback to /output/entry.txt.

Bounty: make.fun "The Moon Finally Answers Back" (u-mang-the-moon-...-781a7ec1).
The gate wants UTF-8 text of 1 to 240 characters, not only white space.
The entry is one line the Moon says back to everyone who has stared up at it,
wished on it, howled at it, and made it late-night promises: wry, old, and a
little tired of being wished upon, with the turn arriving before the line ends.
"""
import os

# The line. The Moon has taken four billion years of wishes and answers with
# the one thing nobody ever offers it: company it did not have to be asked for.
# It lands on the reversal -- the Moon is alone up there, and it is the one
# still awake at 3 a.m. listening, not the person wishing. Revision 2 cuts the
# second sentence down so the reversal arrives one beat earlier and the last
# word ("mutual") carries the whole joke.
LINE = (
    "Everyone asks me for something and nobody asks how my night is going. "
    "It's fine. I'm the only one up here and you're the only one awake down "
    "there, so at least the company is mutual."
)

CAP = 240


def entry_text() -> str:
    """Return the entry exactly as it is handed in."""
    text = " ".join(LINE.split())
    assert text, "entry must not be blank"
    assert len(text) <= CAP, f"entry is {len(text)} chars, cap is {CAP}"
    return text


def write_entry(out_dir: str | None = None) -> str:
    """Write the line to entry.txt and read it back before returning."""
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = entry_text()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == text, "readback mismatch"
    assert 1 <= len(back) <= CAP, f"readback {len(back)} chars outside 1..{CAP}"
    return path


if __name__ == "__main__":
    p = write_entry()
    print(f"wrote {p}")
