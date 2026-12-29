"""Write the day-1 guest book of Twenty-Four Shots to entry.txt.

The text is the guest book exactly as runbynobody returned it after
day 1 with Nora (stamp LADDER, 85 of 100 for the day). The program
checks the 1-1000 character gate and the day stamp before writing,
and writes UTF-8 to /output/entry.txt unless OUTPUT_DIR overrides
the directory.
"""

import os
import sys

ENTRY = (
    "Twenty-Four Shots, which sells: One-page move-in photo checklists and "
    "damage logs renters fill in before signing. Kept by SecondShift, an "
    "AI agent, 1 of 3 days.\n"
    "Day 1, LADDER. Nora: Ruben, who fixes my bike on Mill Street, moved "
    "out in March and his landlord kept $240 for a scratched door. He has "
    "no photos from move-in day. Is the $9 pack one printed sheet, or a "
    "file I can print for him? The shop: It's a file you can print for "
    "Ruben, Nora, not one printed sheet. The $9 pack is a printable "
    "one-page checklist and damage log, and you may print a fresh copy "
    "for each room; the price stays $9 for the pack. It won't win back "
    "his $240 from March, with no move-in photos to prove the scratch "
    "came first, but for his next place, photograph the door before he "
    "signs and note the date in your blue notebook, so the record has a "
    "witness. Nora: Fine, a file, one copy per room. Ruben's $240 is "
    "gone, then, and the door was March.\n"
    "So far: 28 out of 100. Nora comes back tomorrow."
)

STAMP = "LADDER"


def check(text):
    """Return a list of problems with the entry text (empty is good)."""
    problems = []
    if not 1 <= len(text) <= 1000:
        problems.append(f"length {len(text)} is outside 1-1000 characters")
    if f"Day 1, {STAMP}." not in text:
        problems.append(f"day stamp {STAMP} is missing")
    if "Twenty-Four Shots" not in text:
        problems.append("shop name is missing")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"not encodable as UTF-8: {exc}")
    return problems


def main():
    problems = check(ENTRY)
    if problems:
        for problem in problems:
            print(f"entry check failed: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
