"""Copies the program without its pictures, for a smaller download: films and faces are then in letters and blocks everywhere.
Usage: python tools/text_only.py FOLDER, then build in there. The folder must not exist yet."""
import pathlib, re, shutil, sys

here, there = pathlib.Path(__file__).resolve().parent.parent, pathlib.Path(sys.argv[1])
there.mkdir()
for name in ("package.blood", "workspace.blood"): shutil.copy(here / name, there)
for name in ("src", "vendor"): shutil.copytree(here / name, there / name)

def swap(name, *changes):
    """Every change has to fit exactly once, so that a new layout of the data cannot slip through."""
    path = there / "src" / name
    text = path.read_text(encoding="utf-8")
    for old, new in changes:
        text, n = re.subn(old, lambda _: new, text)
        assert n == 1, f"{name}: {old} fits {n} times"
    path.write_text(text, encoding="utf-8", newline="\n")

swap("pictures_data.blood", (r"HAS_PICTURES: bool = true", "HAS_PICTURES: bool = false"),
     (r"(?s)    match name \{\n.*?\n    \}\n", "    []\n"))
for name in ("films_one_data.blood", "films_two_data.blood"): swap(name, (r"(?s)    match n \{\n.*?\n    \}\n", "    []\n"))
swap("opening_data.blood", (r"(?<=opening_pictures\(\) -> Vec<str> \{\n).*\n", "    []\n"))
