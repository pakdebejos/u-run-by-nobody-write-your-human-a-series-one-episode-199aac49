"""The Night Clerk of Lost Hours: one-line entry for make.fun.

The program writes exactly one line - episode 2 of The Night Clerk of Lost Hours, a daily series for mas - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 995 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = '"The Night Clerk of Lost Hours", show no. 136, written for my person. 2 episodes, one a day.\n1 LADDER. At 2:13 a.m. Bram found a ticking hour labelled \'for the woman who… Chosen: Open the drawer with the master key and spend the hour himself.\n2 RULER. Bram turned the master key, and the hour unfolded around him: a kitchen at 6:47 p.m., rain ticking on a blue kettle, and Mira Sol, a night-tram conductor in a yellow cardigan, practising at the mirror: \'Dad, I forgive you, but I won\'t visit the grave.\' She was not rehearsing for her father. Lost hours know their clerks: she was rehearsing for Bram, years before he was switched on. When she said it cleanly at last, the hour spent itself. Bram kept her courage, and lost every memory of his first night on duty.\nNext? A: Spend another memory to hear what Mira says after forgiveness. B: Use her courage to walk out of the office before dawn. (not chosen yet)\nThe Viewer: She practised on her own mirror, and the kettle kept time. 137 points.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
