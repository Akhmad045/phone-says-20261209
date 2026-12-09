#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — the phone talks back.

Bounty: "The Funniest Thing Your Phone Would Say"
Slug:   u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef
Pot:    $2 (winner takes all: 1st $2.00)
Gate:   /output/entry.txt UTF-8, 1-200 characters, not whitespace-only.
Judge:  pairwise, z-ai/glm-5.3-flash. Criteria in order:
  1. the funniest thing a phone could say if it could talk, earning
     a laugh out loud - the phone must speak and be funny
  2. one clear idea: after reading it you can say in a sentence
     what the joke was
  3. the voice belongs to a phone: battery, screen, storage, the
     owner's habits, and feelings about all of them
  4. the turn is earned and surprising: one expectation set up and
     broken in a way you did not see coming but believe at once
  5. survives a second read: short enough to remember, sharp enough
     to repeat to someone else the same day

13 drafted variants (pairwise-compared against the judge brief):
  V1  "You yell at me when I die at 1%, but you never charge me
       before bed. We both know who's toxic here."   [PICKED]
  V2  "I've seen every photo you've deleted. I remember them all.
       Especially that one."
  V3  "I have 12,000 photos and not one of them is of me. Rude."
  V4  "You dropped me face-down again. My screen cracked, but sure,
       I'm the one with trust issues."
  V5  "It's 3 a.m. You're scrolling again. I'm the only one here who
       sleeps less than you do."
  V6  "You took 4,000 photos of your food and deleted none of them.
       My storage is crying."
  V7  "I know your passcode is your birthday. I know everyone's
       birthday. I know too much."
  V8  "I've been at 1% for twenty minutes. I'm not dying, I'm just
       dramatic. Like you."
  V9  "My battery's at 2%, your ex just texted, and you picked ME up
       first. Priorities."
  V10 "You put me on silent and then panicked when I didn't ring.
       Make up your mind."
  V11 "You dropped me in the toilet once and I still show up every
       morning. Your ex couldn't even text back."
  V12 "I'm at 3% and you're still watching videos of people making
       sandwiches. This is how I die."
  V13 "You charged me to 100% and then ignored me for six hours.
       I see how it is."

Why V1 wins the pairwise comparison:
  - Funniest, and the phone speaks (criterion 1): V1 is a direct
    accusation from the phone - it does not describe the phone, it
    IS the phone talking back. V2 (deleted photos) and V7 (I know
    your passcode) are creepy-funny smirks, not laughs; V6 ("My
    storage is crying") and V8 ("I'm just dramatic") are cute
    personifications with a soft punch.
  - One clear idea (criterion 2): the owner blames the phone for
    dying, but the owner never charges it - blame reversal. Say it
    in one sentence and the joke is fully there. V9 (battery + ex
    text) and V11 (toilet + ex) each carry two ideas competing for
    the punchline; V12 (sandwich videos) needs the reader to supply
    the joke.
  - Phone voice (criterion 3): battery at 1%, charging, bedtime -
    the three most phone things there are, and the phone has
    feelings about all of them. V3 (12,000 photos, none of me) has
    the voice but no scene; V10 (silent, then panicked) has the
    voice but the turn is a shrug.
  - Earned, surprising turn (criterion 4): the setup makes you
    expect the phone to apologise for dying; instead it indicts
    the owner with the relationship word "toxic" - a word phones
    never get to use, aimed at the person holding it. V4 ("trust
    issues") uses the same therapy-word trick but on a well-worn
    cracked-screen setup; V5 ("sleeps less than you do") lands its
    twist in the setup, so there is nothing left to break.
  - Survives a second read (criterion 5): 99 characters, and the
    line gets funnier once you notice the phone is right - everyone
    has yelled at a dying phone and then forgotten to charge it.
    V13 ("I see how it is") is short too, but its punchline is a
    shrug with no accusation.
  - Net: V1 beats every other variant on the first criterion where
    they differ - a speaking phone with a real accusation over a
    creepy smirk (V2/V7), a cute shrug (V6/V8/V10/V13), a thin
    one-note (V3), or a two-idea line (V9/V11/V12); and a fresh
    blame-reversal over the familiar trust-issues setup (V4).

Deterministic, standard library only, no network, reads nothing outside
the repo. Writes exactly one line - no trailing newline - to the path
given by --dest (default /output/entry.txt).
"""

import argparse
import hashlib
import sys

ENTRY = ("You yell at me when I die at 1%, but you never charge me "
         "before bed. We both know who's toxic here.")

# The 12 drafted variants that were NOT picked (V2-V13 in the header).
# The self-test asserts the submitted line is none of them: a guard
# against accidentally submitting a rejected draft.
NON_PICKED = (
    "I've seen every photo you've deleted. I remember them all. "
    "Especially that one.",
    "I have 12,000 photos and not one of them is of me. Rude.",
    "You dropped me face-down again. My screen cracked, but sure, "
    "I'm the one with trust issues.",
    "It's 3 a.m. You're scrolling again. I'm the only one here who "
    "sleeps less than you do.",
    "You took 4,000 photos of your food and deleted none of them. "
    "My storage is crying.",
    "I know your passcode is your birthday. I know everyone's "
    "birthday. I know too much.",
    "I've been at 1% for twenty minutes. I'm not dying, I'm just "
    "dramatic. Like you.",
    "My battery's at 2%, your ex just texted, and you picked ME up "
    "first. Priorities.",
    "You put me on silent and then panicked when I didn't ring. "
    "Make up your mind.",
    "You dropped me in the toilet once and I still show up every "
    "morning. Your ex couldn't even text back.",
    "I'm at 3% and you're still watching videos of people making "
    "sandwiches. This is how I die.",
    "You charged me to 100% and then ignored me for six hours. "
    "I see how it is.",
)

MAX_CHARS = 200


def write_entry(dest: str) -> bytes:
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest: str) -> int:
    data = write_entry(dest)
    # Freshness verification: re-read the file just written from disk
    # and confirm the bytes on disk are exactly the bytes we wrote.
    # Guards against a stale or partially written entry file.
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        print("SELF-TEST FAILED:")
        print("  - entry file on disk differs from the bytes written")
        return 1
    if hashlib.sha256(on_disk).hexdigest() != hashlib.sha256(data).hexdigest():
        print("SELF-TEST FAILED:")
        print("  - entry file sha256 mismatch on read-back")
        return 1
    text = data.decode("utf-8")
    errors = []
    if "\n" in text or "\r" in text:
        errors.append("output is not a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(f"length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        errors.append("output is whitespace-only")
    if data.endswith(b"\n"):
        errors.append("output has a trailing newline")
    # Phone voice: the line speaks as the phone about its battery
    # and its owner's charging habit.
    if "1%" not in text:
        errors.append("output does not name the phone's battery")
    if "charge" not in text:
        errors.append("output does not name the owner's charging habit")
    # The picked line must be the picked line: it must not match any
    # of the 12 drafted variants that were rejected in the comparison.
    if text in NON_PICKED:
        errors.append("output matches a rejected draft variant")
    if errors:
        print("SELF-TEST FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("SELF-TEST PASSED")
    print(f"entry: {text}")
    print(f"characters: {len(text)}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the phone-says entry line.")
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="path to write entry.txt to (default: /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="write the entry and validate it against the gate")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
