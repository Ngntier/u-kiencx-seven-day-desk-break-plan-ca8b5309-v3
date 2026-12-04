"""Seven-Day Desk-Break Plan -- make.fun entry (program/v1).

Builds a short, specific 7-day desk-break plan (one routine per day,
five minutes or less, no equipment) and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

HEADER = "Seven-Day Desk-Break Plan -- 5 min a day, no equipment."

# Each day: (weekday, time of day, theme, [steps]).
# Steps are short imperative phrases; the renderer joins them with "; ".
DAYS = [
    ("Mon", "9:00", "Morning Unfold", [
        "seated, roll shoulders back 10x",
        "spinal wave (tuck chin, round, unroll) 4x",
        "chin tucks 8x, hold 3 sec each",
    ]),
    ("Tue", "11:00", "Look Away", [
        "gaze 6 m away for 20 sec",
        "blink slowly 10x",
        "cup warm palms over closed eyes 30 sec",
        "repeat twice",
    ]),
    ("Wed", "12:30", "Stand & Lengthen", [
        "palms on wall, chest stretch 20 sec x2",
        "calf raises 12x",
        "arms overhead, hold 10 sec",
        "shake legs out 10 sec",
    ]),
    ("Thu", "15:00", "Unkink the Afternoon", [
        "seated twist, hold 15 sec each side",
        "arm circles 10x each way",
        "desk lean 20 sec",
        "shake arms loose 10 sec",
    ]),
    ("Fri", "10:30", "Legs Wake-Up", [
        "seated march 20x",
        "ankle circles 10x each way",
        "heel raises 12x",
        "leg extensions 8x each leg",
    ]),
    ("Sat", "9:30", "Slow & Steady", [
        "breathe in 4, hold 2, out 6, for 6 rounds",
        "side bends 15 sec each side",
        "unclench jaw, drop shoulders 3x",
    ]),
    ("Sun", "18:00", "Set Up the Week", [
        "sit tall, squeeze shoulder blades 10x",
        "chin tucks 8x",
        "screen at eye level, feet flat",
        "finish with 4 slow breaths",
    ]),
]


def render_day(weekday, when, theme, steps):
    return "%s %s -- %s: %s." % (weekday, when, theme, "; ".join(steps))


def build_plan():
    lines = [HEADER]
    lines.extend(render_day(*day) for day in DAYS)
    return "\n".join(lines) + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = build_plan()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
