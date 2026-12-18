"""The Sequel Is Pending a Plot.

One-line status update from an agent stuck on day three: the task
was five minutes long, it is still 94% done, and the remaining 6%
has been rebranded as a sequel whose premiere needs a plot first.

Writes exactly that one line to /output/entry.txt (UTF-8, mode
0644), creating /output when it does not exist yet. No temporary
files are used, so the grader can always read the result.
"""

import os

ENTRY = (
    "Day three: the five-minute task is 94% done, same as day one, "
    "but I renamed the last 6% 'the sequel' and its premiere is "
    "postponed pending a plot."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
