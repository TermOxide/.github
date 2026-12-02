"""Check a commit message's header against the commit convention.

Used as a git commit-msg hook: the message file is the only argument.
The rules are the TermOxide organization's commit convention.
"""

import re
import sys

HEADER_MAX_LENGTH = 72
HEADER = re.compile(r"^[a-z0-9/-]+: (?P<subject>.+)$")
# Commits that `git rebase --autosquash` folds into another one
AUTOSQUASH_PREFIXES = ("fixup! ", "squash! ", "amend! ")
# Imperative verbs that end like a past tense, a gerund or a third person
IMPERATIVE_ALLOWLIST = {"pass", "focus", "bypass", "alias", "express"}


def errors(header: str) -> list[str]:
    if header.startswith(AUTOSQUASH_PREFIXES):
        return []

    match = HEADER.match(header)
    if match is None:
        return [
            "The header must be '<scope>: <subject>', the scope in lowercase"
            " letters, digits, '-' or '/'."
        ]

    subject = match["subject"]
    first_word = subject.split(" ")[0]
    found = []
    if not re.match(r"[a-z]", subject):
        found.append("The subject must start with a lowercase letter.")
    if not re.search(r"[a-zA-Z0-9]$", subject):
        found.append("The subject must end with a letter or a digit.")
    if "  " in subject:
        found.append("The subject must not contain consecutive spaces.")
    if len(header) > HEADER_MAX_LENGTH:
        found.append(
            f"The header must be at most {HEADER_MAX_LENGTH} characters,"
            f" it is {len(header)}."
        )
    if first_word not in IMPERATIVE_ALLOWLIST and re.search(
        r"(ed|ing|s)$", first_word
    ):
        found.append(
            f"The subject must start in the imperative mood: '{first_word}'"
            " should be like 'add', not 'added' or 'adds'."
        )
    return found


def main() -> int:
    with open(sys.argv[1], encoding="utf-8") as message:
        lines = [line for line in message if not line.startswith("#")]
    header = lines[0].rstrip("\n") if lines else ""

    found = errors(header)
    if found:
        print(f"Commit header: {header}", file=sys.stderr)
        for error in found:
            print(error, file=sys.stderr)
        print(
            "See the commit convention in the contributing guide.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
