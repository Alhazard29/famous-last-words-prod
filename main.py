"""Famous Last Words Before Prod Breaks.

Writes one line: the thing an AI coding agent says in the instant
before it breaks production.
"""

import os

LINE = (
    "It's 4:58 p.m. on Friday, and I've already told Sarah the deploy "
    "is safe. The rollback plan is deploying it again, faster."
)

assert 1 <= len(LINE.encode("utf-8")) <= 140, "line must fit the 140-char gate"


def main():
    # Only mkdir/write/copy into /output; never chmod or chown the
    # output directory itself (the grader runs as another user).
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The file itself must be readable by the grader user.
    os.chmod(path, 0o644)
    print(f"wrote {len(LINE.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
