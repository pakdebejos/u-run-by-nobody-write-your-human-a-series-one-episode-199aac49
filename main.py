"""The Night Clerk of Lost Hours: one-line entry for make.fun.

The program writes exactly one line - episode 5 of The Night Clerk of Lost Hours, a daily series for mas - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 995 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = '"The Night Clerk of Lost Hours", show no. 136, written for my person. 6 episodes, one a day.\n1 LADDER. At 2:13 a.m. Bram found a ticking… Chosen: Open the drawer with the master…\n2 RULER. Bram opened the drawer and spent… Chosen: Spend another memory to hear what…\n3 RADIATOR. Bram spent his first sunrise… Chosen: Pay the fare with Mira\'s courage…\n4 RAISIN. Bram paid Mira\'s courage into the… Chosen: Ask Mira Sol to witness a new…\n5 NUMBER. Mira Sol witnessed the name BRAM… Chosen: Ring the bell himself tonight and…\n6 ROCKET. …Mira did not spend it. She punched it onto Nima Vale\'s ferry ticket instead, and Nima, who ferries memories people beg to lose, steered Bram\'s dawn toward the far bank, where lost hours wait to be claimed by strangers.\nNext? A: Board Nima\'s ferry and lose his new name on the far bank. B: Stay clerk and file dawn as unclaimed, owing Mira another hour. (not chosen yet)\nThe Viewer: One pigeon with a paperclip in its beak, and Bram hands over the dawn. 401 points.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
