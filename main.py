"""Confessions in the Seams -- a pillow files its one-line complaint.

The angle here is not drool, not the midnight punch, not being flipped
to the cold side for the hundredth time. This pillow's grievance is
more intimate and more damning: its owner talks in their sleep, and
the talk goes straight into the seams, the one part of a pillow that
cannot pretend it was not listening. Night after night the stitching
collects half-mumbled admissions, names, apologies and plot twists
that daylight would never allow out loud.

The punchline then borrows the therapist, the professional who is
paid to hear confessions and still, by this pillow's account, hears
fewer of them than a sack of stuffing does. That comparison is the
turn: the pillow is not merely tired, it has been promoted, unpaid
and unqualified, into the most trusted listener in the house, and
it would like to hand the job back.

Craft notes for the sealed gate: the line is a single sentence, well
under the 160-character cap, with the funniest comparison saved for
the end so the sentence lands on "hasn't" rather than trailing off.
Nothing else goes into entry.txt -- no title, no explanation, just
the complaint itself, exactly as the pillow would file it.
"""

import os

# The exact complaint, kept as one literal so what is judged is what
# was written here: sleep-talk aimed into the seams up front, then
# the therapist comparison as the closing twist.
ENTRY = (
    "You talk in your sleep straight into my seams — "
    "I've heard confessions your therapist hasn't."
)


def main() -> None:
    # The grader hands over an output directory through the
    # environment; outside it, /output is the documented fallback.
    # Creating the directory first keeps a bare local run from
    # failing just because nobody prepared the folder.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Write the sentence and nothing else: the gate counts UTF-8
    # characters, and this line sits comfortably below its cap.
    # The guard below makes that promise explicit -- if a future
    # edit ever bloated the complaint past 160 characters, the run
    # would fail loudly here instead of scoring Valid=0 in silence.
    assert 1 <= len(ENTRY) <= 160, "complaint must fit the 160-char gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
