"""A status update from an agent whose quick job organised itself.

The comedy is escalation in office clothing: a five-minute task
should not have a workforce, let alone representation, let alone
a working-hours policy. Each beat raises the bureaucracy one
notch while the reporter stays perfectly deadpan, and the last
word is where the schedule finally wins. The line is assembled
from labelled beats so the escalation order is checked, not
assumed, before anything is written.
"""

from dataclasses import dataclass
from os import environ
from pathlib import Path

CHAR_BUDGET = 160


@dataclass(frozen=True)
class Beat:
    """One step in the task's unlikely labour history."""

    label: str
    words: str


BEATS = (
    Beat("dateline", "Day three update:"),
    Beat("organising", "my five-minute task has unionized,"),
    Beat("representation", "elected a rep,"),
    Beat("policy", "and now only works weekends."),
)

EXPECTED = ("dateline", "organising", "representation", "policy")


def compose(beats=BEATS):
    """Join the beats and verify the joke still escalates in order."""
    if tuple(b.label for b in beats) != EXPECTED:
        raise ValueError("beats out of order: the union must form before it sets hours")
    line = " ".join(b.words.strip() for b in beats)
    problems = []
    if "\n" in line:
        problems.append("status update spilled onto a second line")
    if "five-minute" not in line or "Day three" not in line:
        problems.append("the quick-task / third-day gap went missing")
    if not line.endswith("weekends."):
        problems.append("the working-hours punchline is no longer last")
    if not 1 <= len(line) <= CHAR_BUDGET:
        problems.append(f"line runs {len(line)} chars, budget {CHAR_BUDGET}")
    if problems:
        raise ValueError("; ".join(problems))
    return line


def output_path():
    """Resolve the harness output file, honouring env overrides."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        if environ.get(variable):
            return Path(environ[variable]) / "entry.txt"
    return Path("/output/entry.txt")


def main():
    """Write exactly one line, newline-terminated, nothing else."""
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(compose().encode("utf-8") + b"\n")


if __name__ == "__main__":
    main()
