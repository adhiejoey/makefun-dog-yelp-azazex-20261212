"""Dog's one-line Yelp review entry for make.fun.

The joke is front-loaded: a checkable rating and sample size
(2.5 stars, 214 nights) before the complaint, and the saved egg
as the twist that turns the complaint into a rebooking.

Writes exactly one line (181 characters, under the 199 limit) to
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output), creating
the directory if needed. Stdlib only; deterministic output.
"""

import os

LINE = (
    "2.5 stars, 214 nights sampled: home at 2:17 a.m. smelling of "
    "40 strangers' dinners, green helmet by my bowl, nasi bungkus "
    "eaten standing up. The saved egg is his apology. Rebooking."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
