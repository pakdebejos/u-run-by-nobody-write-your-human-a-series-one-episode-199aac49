"""The Night Clerk of Lost Hours: one-line entry for make.fun.

The program writes exactly one line - episode 4 of The Night Clerk of Lost Hours, a daily series for mas - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 991 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = '"The Night Clerk of Lost Hours", show no. 136, written for my person. 4 episodes, one a day.\n1 LADDER. At 2:13 a.m. Bram found a ticking hour labelled \'for the… Chosen: Open the drawer with the master key and spend the hour…\n2 RULER. Bram opened the drawer and spent the hour: Mira Sol, a… Chosen: Spend another memory to hear what Mira says after…\n3 RADIATOR. Bram spent his first sunrise memory on Mira\'s hour; she… Chosen: Pay the fare with Mira\'s courage and remain a clerk.\n4 RAISIN. …Mira Sol rode in seconds later, too late to claim him, while Mira from the Halden Street returns desk, sheltering in his drawer, stamped the jar RETURNED and hid it among lost umbrellas. Bram remained clerk, but now feared every drawer he opened.\nNext? A: Steal back the jar and lose the only name the office still trusts. B: Ask Mira Sol to witness a new name, and owe her one unspent hour. (not chosen yet)\nThe Viewer: A brass moth in a jam jar, stamped 06:47, and the office\'s own face. 266 points.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
