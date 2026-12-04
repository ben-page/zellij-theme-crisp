#!/usr/bin/env python3
"""Print every color of a Zellij theme so it can be judged by eye.

usage: preview.py themes/crisp-dark.kdl    (a theme file)
       preview.py crisp-dark               (a theme in ~/.config/zellij/themes)

Each row shows one terminal color three ways:
  ansi   - the real ANSI color code, drawn by the theme active in this terminal
  hex    - the theme file's own value, drawn in true color on its background
  block  - the color as a background behind the theme's text color
Then a few UI samples (tabs, frames, selections) from the same theme file.
"""
import os
import re
import sys

arg = sys.argv[1] if len(sys.argv) > 1 else "crisp-dark"
path = arg if arg.endswith(".kdl") else os.path.expanduser(f"~/.config/zellij/themes/{arg}.kdl")
src = open(path).read()
name = re.search(r"themes\s*\{\s*([\w-]+)\s*\{", src).group(1)


def block(component):
    m = re.search(component + r"\s*\{([^}]*)\}", src)
    return dict(re.findall(r'(\w+)\s+"(#[0-9a-fA-F]{6})"', m.group(1))) if m else {}


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def fg(h):
    return "\x1b[38;2;%d;%d;%dm" % rgb(h)


def bg(h):
    return "\x1b[48;2;%d;%d;%dm" % rgb(h)


R = "\x1b[0m"
B = "\x1b[1m"
term = block("terminal_colors")
text = block("text_unselected")
page_bg, page_fg = text["background"], text["base"]
W = 86


def line(s, visible):
    print(bg(page_bg) + s + bg(page_bg) + " " * max(0, W - visible) + R)


line(fg(page_fg) + B + f"  {name}" + R + bg(page_bg) + fg(page_fg) + f"   background {page_bg}   text {page_fg}", 50 + len(name))
line("", 0)
sample = "The quick brown fox 0123"
order = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
line(fg(page_fg) + "  color             ansi (live)               hex (theme file)          block", 76)
for i, base in enumerate(order):
    for bright in (False, True):
        key = ("bright_" if bright else "") + base
        hexv = term.get(key)
        if not hexv:
            continue
        code = (90 if bright else 30) + i
        label = f"  {key:<15} {hexv}"
        ansi = f"\x1b[{code}m{sample}"
        ansi_bold = f"\x1b[1;{code}m!"
        true = fg(hexv) + sample
        blk = bg(hexv) + fg(page_fg) + "  text  " + fg("#111111") + " dark " + R
        line(fg(page_fg) + label + "  " + ansi + R + bg(page_bg) + ansi_bold + R + bg(page_bg) + "  " + true + R + bg(page_bg) + "  " + blk, 2 + 15 + 8 + 2 + 24 + 1 + 2 + 24 + 2 + 14)
line("", 0)

line(fg(page_fg) + B + "  UI" + R, 4)
sel, unsel, hover = block("ribbon_selected"), block("ribbon_unselected"), block("ribbon_hover")
arrow = ""
tabs = ""
vis = 2
for label, d in (("active tab", sel), ("other tab", unsel), ("hovered tab", hover)):
    if d:
        tabs += fg(page_bg) + bg(d["background"]) + arrow + fg(d["base"]) + B + f" {label} " + R + fg(d["background"]) + bg(page_bg) + arrow
        vis += len(label) + 4
line("  " + tabs, vis)
for comp in ("frame_selected", "frame_unselected", "frame_highlight", "exit_code_success", "exit_code_error", "table_title"):
    d = block(comp)
    if d:
        line(fg(d["base"]) + f"  ── {comp} {d['base']} ──", 10 + len(comp) + 7)
for comp in ("text_selected", "list_selected", "table_cell_selected"):
    d = block(comp)
    if d:
        line("  " + bg(d["background"]) + fg(d["base"]) + f" {comp}: {d['base']} on {d['background']} " + R, 2 + len(comp) + 26)
emph = block("text_unselected")
parts = "".join(fg(emph[k]) + f" {k} {emph[k]} " for k in ("emphasis_0", "emphasis_1", "emphasis_2", "emphasis_3") if k in emph)
line(" " + parts, 1 + 4 * 21)
