# crisp: a Zellij theme

A dark and a light theme for [Zellij](https://zellij.dev) with crisp contrast and calm colors: softer than Zellij's
default, without going washed out.

| crisp-dark | crisp-light |
|---|---|
| ![crisp-dark preview](images/crisp-dark.svg) | ![crisp-light preview](images/crisp-light.svg) |

- **Readable:** every terminal color has at least 6:1 contrast against the background (bright variants on the
  light theme at least 5:1), so `ls`, `git` and compiler output stay sharp.
- **Calm:** saturation is kept below Zellij's default, and the background is a soft near-black or near-white rather
  than pure black or white.
- **Consistent UI:** tabs, pane borders and selections use the theme's own blue instead of grays.
- **Complete:** both themes set the UI colors *and* the 16 terminal colors, so Zellij's built-in terminal window
  (`zellij terminal`) uses them too.

## Install

```sh
mkdir -p ~/.config/zellij/themes
cd ~/.config/zellij/themes
curl -LO https://raw.githubusercontent.com/ben-page/zellij-theme-crisp/main/themes/crisp-dark.kdl
curl -LO https://raw.githubusercontent.com/ben-page/zellij-theme-crisp/main/themes/crisp-light.kdl
```

Then pick one in `~/.config/zellij/config.kdl`:

```kdl
theme "crisp-dark"
```

Or let Zellij choose by the light or dark palette your terminal reports (leave `theme` unset):

```kdl
theme_dark "crisp-dark"
theme_light "crisp-light"
```

Open a new window or session to see the change.

## Recommended font

The themes were tuned with **Hack at 10 pt**. Themes can't set a font. In Zellij's built-in terminal
window, set it in `config.kdl`:

```kdl
terminal {
    font "Hack"
    font_size 10
}
```

In another terminal emulator, set the font in that terminal's own settings.

## Palette

| color | crisp-dark | crisp-light |
|---|---|---|
| background | `#1b1c1f` | `#eeeeeb` |
| text | `#dadada` | `#1c1e22` |
| black | `#33353a` | `#1c1e22` |
| red | `#fe6f63` | `#ac2220` |
| green | `#83ca40` | `#1d6717` |
| yellow | `#dab05e` | `#705419` |
| blue | `#44aefe` | `#1654b7` |
| magenta | `#ba81e7` | `#8526bd` |
| cyan | `#3dbbca` | `#1b626b` |
| white | `#dadada` | `#c4c3bd` |
| bright black | `#8b8d96` | `#4e5157` |
| bright red | `#fe958a` | `#c02826` |
| bright green | `#a0da6f` | `#23741c` |
| bright yellow | `#eccc8d` | `#80601d` |
| bright blue | `#7dc3fe` | `#1b5fcd` |
| bright magenta | `#cda3ef` | `#962bd5` |
| bright cyan | `#7dd1db` | `#216e78` |
| bright white | `#f2f1ec` | `#ffffff` |

## Preview tools

- `tools/preview.py themes/crisp-dark.kdl` prints every color of a theme in your terminal, next to the colors your
  terminal is actually using.
- `tools/render-svg.py themes/crisp-dark.kdl images/crisp-dark.svg` regenerates the preview images.

## Tips

- Programs with their own color schemes keep them. If text from one looks faint after switching between light and
  dark, switch that program's theme too. For example, Claude Code's `/theme` has an `auto` setting that follows the
  terminal.
- On `crisp-light`, the terminal's "white" is a light gray meant for backgrounds. A program that assumes a dark
  background and prints white text will be hard to read there.

## License

Public domain under [CC0 1.0](LICENSE): use, change and share it however you like, no credit needed.
