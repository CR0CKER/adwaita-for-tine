# Icons

- `*.svg`: GNOME's symbolic icons, unmodified. `coffee-mug`, `contrast`, `draw-rectangle`, `external-link`, `filter`
  come from GNOME's icon-development-kit (commit ec29596a, CC0 1.0), the rest from
  adwaita-icon-theme 49.0 (LGPL-3.0-only or CC-BY-SA-3.0). The [LICENSE](../LICENSE) lists each.
- `map.json`: every icon in Tine's source. `icon` names the GNOME icon that replaces it, `keep` says
  why Tine's stays, `in` is the element a typed character is replaced in, `font` the font it uses, and
  `by: "hand"` means section 10 of `global.css` draws it.

`../scripts/icon-audit.py` checks the map against Tine, `../scripts/icons.py` writes it into
`global.css`; its `--import` copies in an icon that the map newly names.
