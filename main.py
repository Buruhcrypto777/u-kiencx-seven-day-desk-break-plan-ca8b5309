"""Seven-Day Desk-Break Plan -- make.fun entry.

One short seven-day desk-break plan for office workers: one routine a
day, five minutes or less, no equipment. Each day names the exact moves,
how long to hold or repeat them, and when in the workday to do them.

CANDIDATES SCORED AGAINST THE JUDGE'S CRITERIA (in order):
1. on-subject 7-day plan, 2. safety, 3. specificity, 4. beginner-followable
in <=5 min/day, 5. genuinely eases desk strain.

A. CHOSEN -- themed days (neck, eyes, posture, back, wrists, full
reset, breathe). Every move is gentle and seated or standing beside the
chair; no deep bends, no twisting under load, no fast neck rotations,
plus one safety line. Each day states its time, exact moves, holds and
reps. All four elements appear: stretches every day, eye rest Tue and
Sat (20-20-20), posture Wed, breathing Tue, Sat and Sun. 945 chars.
B. SAME ROUTINE EVERY DAY -- one 5-minute routine copied seven times.
Loses on 3 and 5: days are not distinct, and one short routine cannot
cover neck, back, wrists, eyes, posture and breathing without rushing;
it reads as one routine, not a plan.
C. ULTRA-SHORT, TWO MOVES A DAY -- strongest on 4, but thin: eyes,
posture and breathing each appear once at most, and moves lack holds
and reps. Loses on 1 and 3.
"""

import os

ENTRY = (
    "SEVEN-DAY DESK-BREAK PLAN - 5 min a day, no equipment\n"
    "Move gently, never force a stretch; stop if it hurts.\n"
    "Mon 10:00 - Neck & shoulders: slow neck tilts x3 each side, hold "
    "10 s; shoulder rolls x10 each way; chin tucks x10, hold 3 s.\n"
    "Tue 11:00 - Eyes & breath: look 20 ft away 20 s, repeat x6; slow "
    "blinks x10; breathe in 4, out 6, x6.\n"
    "Wed 15:00 - Posture reset: sit tall; squeeze shoulder blades, hold "
    "5 s x10; chest opener, hold 10 s x3; chin tucks x10.\n"
    "Thu 10:30 - Back & twist: seated twist, hold 15 s each side x2; "
    "reach up, lean side to side 10 s each; shoulder rolls x10.\n"
    "Fri 14:00 - Wrists & hands: wrist circles x10 each way; spread "
    "fingers, hold 5 s x5; shake hands 30 s; open and close fists x10.\n"
    "Sat 09:00 - Full reset: stand, reach up 10 s; slow neck tilts x3 "
    "each side; look 20 ft away 20 s; breathe in 4, out 6, x6.\n"
    "Sun 18:00 - Breathe & unwind: sit tall; breathe in 4, out 6, x8; "
    "shoulder rolls x10; slow neck tilts x3 each side."
)


def validate_entry(text):
    """Self-check: gate 1-1000 chars, 7 labelled days, all four elements."""
    assert 1 <= len(text) <= 1000, f"gate: {len(text)} chars"
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    assert all(d in text for d in days), "missing a day"
    assert "20 ft away" in text, "no eye rest (20-20-20)"
    assert "Posture" in text, "no posture work"
    assert "breathe in 4" in text, "no breathing reset"
    assert text.isascii(), "must be pure ASCII"
    return True


def main():
    validate_entry(ENTRY)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
