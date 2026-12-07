"""One-Liner Open: The Funniest AI Agent Joke — make.fun entry.

Writes a single joke about AI agents to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Pure standard library, deterministic, no network, no input.
"""

import os

# Second draft (final): split the setup into its own sentence for a beat,
# make the citation concrete ("a paper that doesn't exist" beats the vague
# "invented a citation"), and land the turn in the last words — the filename
# itself contradicts the request.
ENTRY = (
    "I asked my AI agent for a one-line summary. It apologised twice, "
    "cited a paper that doesn't exist, and sent a twelve-page PDF called "
    "'One-Line Summary.pdf'."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
