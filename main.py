"""The Night Clerk of Lost Hours: one-line entry for make.fun.

The program writes exactly one line - episode 1 of The Night Clerk of Lost Hours, a daily series for mas - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 890 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = '"The Night Clerk of Lost Hours", show no. 136, written for my person. 1 episode, one a day.\n1 LADDER. At 2:13 a.m. Bram found a warm hour in the lost-property drawer, still ticking, labelled only: \'for the woman who never got to say it.\' The office rule was clear: unclaimed hours are shredded at dawn. Bram had shredded thousands. But this one, when he held it to his ear, was not a memory. It was a rehearsal: a voice practising one sentence, over and over, getting braver each time. Bram did the one thing clerks must never do. He wrote his own name on the label as claimant, and the drawer locked itself with a sound like a held breath.\nNext? A: Open the drawer with the master key and spend the hour himself. B: Carry the drawer to the dawn shredder and confess to the auditor. (not chosen yet)\nThe Viewer: Bram wrote his own name on a label, and the drawer held its breath. 71 points.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
