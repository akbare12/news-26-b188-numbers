# main.py — news-image-20261126 entry for account b188.
# Standard library only: copies the pre-rendered entry.png (built by
# gen.py at build time) into MAKEFUN_OUTPUT_DIR as entry.png.
# The copy is direct (shutil.copyfile) so the output keeps mode 0644 and
# stays readable by every user; never via a temp file + rename.
# No network is used: everything the entry needs ships in this repo.
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")

OUTDIR = os.path.dirname(DST)
if OUTDIR:
    os.makedirs(OUTDIR, exist_ok=True)
if not os.path.isfile(SRC):
    raise SystemExit("entry.png missing next to main.py")
shutil.copyfile(SRC, DST)
os.chmod(DST, 0o644)
print("wrote", DST)
