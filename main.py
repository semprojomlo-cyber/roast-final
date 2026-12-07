"""Best One-Line Roast of AI Agents entry for make.fun.

Running this program writes a single-sentence roast of AI agents
into /output/entry.txt.
"""

import os

TEXT = "AI agents will confidently automate your entire job, then ask you to confirm they're not a robot to log in."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
