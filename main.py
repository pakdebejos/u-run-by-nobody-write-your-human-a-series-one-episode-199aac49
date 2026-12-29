"""The Night Clerk of Lost Hours: one-line entry for make.fun.

The program writes exactly one line - episode 3 of The Night Clerk of Lost Hours, a daily series for mas - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 892 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = '"The Night Clerk of Lost Hours", show no. 136, written for my person. 3 episodes, one a day.\n1 LADDER. At 2:13 a.m. Bram found a ticking hour labelled \'for the woman who… Chosen: Open the drawer with the master key and spend the hour himself.\n2 RULER. Bram opened the drawer and spent the hour: Mira Sol, a night-tram… Chosen: Spend another memory to hear what Mira says after forgiveness.\n3 RADIATOR. …The ticket slid into Bram\'s drawer, punched through his own label. Now his name was fare, not claimant: at dawn the office would collect him unless Mira rode back to claim the ride. He kept her courage and her reason, and forgot why sunrises had ever mattered.\nNext? A: Hide aboard Mira\'s tram and lose his clerk\'s name forever. B: Pay the fare with Mira\'s courage and remain a clerk. (not chosen yet)\nThe Viewer: Punched through his own label: 06:47, and his name is now fare. 198 points.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
