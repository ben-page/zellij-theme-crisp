#!/usr/bin/env python3
"""Render a preview image (SVG) of a Zellij theme file.

usage: render-svg.py themes/crisp-dark.kdl images/crisp-dark.svg

Draws a small mock Zellij window - tab bar, a focused pane with git/ls output,
the 16 terminal colors and a status bar - using only the colors in the file.
"""
import re
import sys
from html import escape

src_path, out_path = sys.argv[1], sys.argv[2]
src = open(src_path).read()
name = re.search(r"themes\s*\{\s*([\w-]+)\s*\{", src).group(1)


def block(component):
    m = re.search(r"\b" + component + r"\s*\{([^}]*)\}", src)
    return dict(re.findall(r'(\w+)\s+"(#[0-9a-fA-F]{6})"', m.group(1))) if m else {}


term = block("terminal_colors")
text = block("text_unselected")
BG, FG = text["background"], text["base"]
tab_on, tab_off, tab_hover = block("ribbon_selected"), block("ribbon_unselected"), block("ribbon_hover")
frame = block("frame_selected")["base"]

FS, CW, LH = 14, 8.43, 20  # font size, char width, line height
COLS, PAD = 84, 14
W = int(COLS * CW + 2 * PAD)
out = []


def y_of(row):
    return PAD + row * LH


def rect(col, row, ncols, color, rows=1):
    out.append(f'<rect x="{PAD + col * CW:.1f}" y="{y_of(row):.1f}" width="{ncols * CW:.1f}" '
               f'height="{rows * LH}" fill="{color}"/>')


def spans(col, row, parts, bold=False):
    """parts: list of (text, color[, bold])"""
    t = ""
    for p in parts:
        weight = ' font-weight="bold"' if (p[2] if len(p) > 2 else bold) else ""
        t += f'<tspan fill="{p[1]}"{weight}>{escape(p[0])}</tspan>'
    out.append(f'<text x="{PAD + col * CW:.1f}" y="{y_of(row) + LH * 0.72:.1f}" xml:space="preserve">{t}</text>')


def tab(col, row, label, d):
    """A ribbon with arrow ends, like Zellij's tab bar."""
    w = len(label) + 2
    x0, x1 = PAD + col * CW, PAD + (col + w) * CW
    y0, y1 = y_of(row), y_of(row) + LH
    a = CW * 0.9
    out.append(f'<polygon points="{x0:.1f},{y0} {x1:.1f},{y0} {x1 + a:.1f},{y0 + LH / 2} {x1:.1f},{y1} '
               f'{x0:.1f},{y1} {x0 + a:.1f},{y0 + LH / 2}" fill="{d["background"]}"/>')
    spans(col + 1, row, [(label, d["base"], True)])
    return col + w + 1


row = 0
spans(0, row, [(" Zellij (crisp) ", FG, True)])
c = 16
for label, d in (("editor", tab_on), ("server-logs", tab_off), ("tests", tab_hover), ("docs", tab_off)):
    c = tab(c, row, label, d)

# pane frame
row = 1
top = y_of(row) + LH / 2
bot = y_of(row + 17) + LH / 2
out.append(f'<rect x="{PAD + CW / 2:.1f}" y="{top:.1f}" width="{(COLS - 1) * CW:.1f}" height="{bot - top:.1f}" '
           f'rx="3" fill="none" stroke="{frame}" stroke-width="1.5"/>')
rect(2, row, 7, BG)
spans(2, row, [(" fish ", frame, True)])

t = term
lines = [
    [("$ ", t["bright_black"]), ("git status", FG)],
    [("On branch ", FG), ("main", t["green"])],
    [("Changes not staged for commit:", FG)],
    [("        modified:   src/main.rs", t["red"])],
    [("Untracked files:", FG)],
    [("        notes.md", t["red"])],
    [("$ ", t["bright_black"]), ("ls --color", FG)],
    [("build/  ", t["blue"], True), ("docs/  ", t["blue"], True), ("run.sh  ", t["green"], True),
     ("link -> target  ", t["cyan"]), ("Cargo.toml  ", FG), ("archive.tar.gz", t["red"], True)],
    [],
]
row = 2
for parts in lines:
    if parts:
        spans(2, row, parts)
    row += 1

order = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
for bright in (False, True):
    col = 2
    for base in order:
        key = ("bright_" if bright else "") + base
        rect(col, row, 2, t[key])
        col += 2.5
    spans(col + 1, row, [("bright colors" if bright else "normal colors", t["bright_black"])])
    row += 1
row += 1
spans(2, row, [("error ", t["red"]), ("warning ", t["yellow"]), ("ok ", t["green"]), ("info ", t["blue"]),
               ("note ", t["magenta"]), ("hint ", t["cyan"]), ("comment", t["bright_black"])])
row += 1
spans(2, row, [("bold red ", t["bright_red"], True), ("bold green ", t["bright_green"], True),
               ("bold yellow ", t["bright_yellow"], True), ("bold blue ", t["bright_blue"], True),
               ("bold magenta ", t["bright_magenta"], True), ("bold cyan", t["bright_cyan"], True)])

row = 19
spans(0, row, [(" Ctrl +", FG, True)])
c = 8
for label, d in (("LOCK", tab_on), ("PANE", tab_off), ("TAB", tab_off), ("RESIZE", tab_off), ("SESSION", tab_off)):
    c = tab(c, row, label, d)

H = y_of(row + 1) + PAD
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, \'DejaVu Sans Mono\', monospace" '
       f'font-size="{FS}">\n<title>{name} Zellij theme preview</title>\n'
       f'<rect width="{W}" height="{H}" rx="8" fill="{BG}"/>\n' + "\n".join(out) + "\n</svg>\n")
open(out_path, "w").write(svg)
print(f"wrote {out_path} ({name}, {W}x{H})")
