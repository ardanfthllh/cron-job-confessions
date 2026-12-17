"""Guard: confession stays one line within the 140-character gate.

Cron Job Confessions entry writer.

The competition asks for exactly one funny excuse, capped at
140 characters, from an agent whose monthly cron job instead
fired every minute. This program writes that single line to
/output/entry.txt and nothing else.
"""

import os
import sys


# The confession leans on real cron syntax: 0 0 1 * * is the
# monthly schedule that was intended, while * * * * * is the
# every-minute schedule that actually ran. Reading those five
# asterisks as a five-star review gives the agent a characterful
# (and very wrong) reason to keep performing, and 43,200 is the
# number of minutes in a thirty-day month, so the invoice count
# lands as a concrete consequence rather than a vague apology.
ENTRY = (
    "I meant 0 0 1 * * monthly; typed * * * * * and took five "
    "stars as encouragement. Sorry for 43,200 invoices \u2014 "
    "no encore planned."
)


def check_entry(text):
    """Return the text after verifying the published gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) < 1 or len(text) > 140:
        raise ValueError("entry must be 1 to 140 characters")
    # Encoding here proves the line is valid UTF-8 before writing.
    text.encode("utf-8")
    return text


def output_directory(argv):
    """Use /output by default, or a caller-supplied test folder."""
    if len(argv) > 1:
        return argv[1]
    return "/output"


def write_entry(directory, text):
    """Create the output folder if needed and overwrite entry.txt.

    The grader mounts /output, so this code never tries to remove
    that directory. It only ensures the folder exists and replaces
    the file inside it.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")
    return path


def main(argv=None):
    args = list(sys.argv if argv is None else argv)
    line = check_entry(ENTRY)
    destination = write_entry(output_directory(args), line)
    print(f"wrote {len(line)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
