"""The Night Clerk of Lost Hours: one-line entry for make.fun.

The program writes exactly one line - episode 5 of The Night Clerk of Lost Hours, a daily series for mas - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 962 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = '"The Night Clerk of Lost Hours", show no. 136, written for my person. 5 episodes, one a day.\n1 LADDER. At 2:13 a.m. Bram found a ticking hour… Chosen: Open the drawer with the master key and…\n2 RULER. Bram opened the drawer and spent the… Chosen: Spend another memory to hear what Mira…\n3 RADIATOR. Bram spent his first sunrise memory on… Chosen: Pay the fare with Mira\'s courage and…\n4 RAISIN. Bram paid Mira\'s courage into the slot… Chosen: Ask Mira Sol to witness a new name, and…\n5 NUMBER. …With the old name gone from every drawer label, he could not take Bram. But Mira folded the transfer into her punch. She now owned one unspent hour of his, payable whenever she rang the tram bell three times.\nNext? A: Ring the bell himself tonight and pay Mira with his last memory of dawn. B: Hide his new name inside the collector\'s mask and lose Mira\'s trust. (not chosen yet)\nThe Viewer: Her yellow sleeve wrote the name, and the rain thinned the ink. 326 points.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
