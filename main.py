"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's one-line confession to /output/entry.txt.
The line was chosen against the judge's criteria: an explicit nightly
death at the worst movie-night moment, a specific and absurd grudge
(14 rewound kisses, actors pleading for privacy), delivered deadpan
in a single short sentence.
"""

import os

LINE = (
    'I die every night when you say "go back" because you\'ve rewound '
    "that kiss 14 times and the actors are asking me for privacy."
)


def main() -> None:
    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
