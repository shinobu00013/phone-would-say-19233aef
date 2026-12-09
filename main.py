"""The funniest thing your phone would say.

Writes one line, in the phone's own voice, to /output/entry.txt.
The phone stalls at 1% on purpose — not dying, just watching the panic.
Deterministic, stdlib-only, no network, no clock, no randomness.
"""

import os

ENTRY = "I've been at 1% for twenty whole minutes. I'm not dying. I'm watching you panic."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
