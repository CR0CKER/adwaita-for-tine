# Adwaita for Tine

Makes [Tine](https://github.com/martinkoutecky/tine), the Logseq-compatible outliner, look like a
native GNOME app: Adwaita colours, GNOME's icons throughout, GNOME Files' sidebar, round GNOME
buttons, light and dark. It is a port of
[Adwaita for Logseq](https://github.com/CR0CKER/adwaita-for-logseq) (v0.3.3), so Tine and Logseq look
alike side by side. One difference: that theme keeps Logseq's own icons in the sidebar.

Built for **Tine 0.10** (checked against Tine Beta 0.10.0-beta.2) on GNOME 49. The CSS targets
Tine's markup, which can change between releases; for Tine 0.9, use
[v1.0.1](https://github.com/CR0CKER/adwaita-for-tine/releases/tag/v1.0.1).

![Adwaita for Tine in light mode: GNOME Files-style sidebar with Journals, All pages and Favorites, a flat header bar, and a page with tasks](docs/screenshots/light.png)

![The same window in dark mode](docs/screenshots/dark.png)

The screenshots show both parts together: the colours of `theme.json` and the layout of `global.css`.

## What's in it

Tine has two theming layers, and neither can carry everything, so the theme comes in two parts:

| File | Tine calls it | What it can hold | What this one sets |
|---|---|---|---|
| `theme.json` | a theme package | ~20 Logseq colour tokens, literal colours only (no `var()`, no `url()`) | The Adwaita palette for light and dark: surfaces, text, borders, selection, highlights, and the accent for links, tags and bullets |
| `global.css` | device global CSS | any CSS | Everything else: fonts, layout, buttons, icons, motion |

Tine's plugins can't inject CSS, so a plugin isn't an option.

The configuration is fixed rather than set in options: the **yellow** GNOME accent, Adwaita for
Logseq's **"Text Editor (Adwaita scheme)"** text colours, **Adwaita Sans** and **Adwaita Mono**,
**close-only** window controls, and the **graph picker as the sidebar's title**. To change the accent, see
[Changing the accent](#changing-the-accent).

## Install

1. **Theme package:** in Tine, Settings → Appearance → Theme packages, install **Adwaita** from the
   community catalogue, or choose this repo's `theme.json` by hand; then select **Adwaita**.
2. **CSS:** copy `global.css` to Tine's config folder. Tine reloads it when its window regains
   focus:

   ```bash
   cp global.css ~/.config/page.tine.TineBeta/global.css   # Tine Beta
   cp global.css ~/.config/page.tine.Tine/global.css       # stable Tine
   ```

   Or paste it in Settings → Appearance → Edit global CSS. Don't put it in the graph's
   `logseq/custom.css`: Logseq reads that file too, and it would fight Adwaita for Logseq there.

To undo: select another theme, and empty `global.css`. The CSS applies whichever theme is selected.

Also recommended:

- **Window frame:** leave Settings → Appearance → *native window frame* off. The theme styles Tine's
  own frameless title bar.
- **Rounded window corners:** Tine's window is an opaque GTK window with no transparency option, so
  CSS can't round it. The GNOME Shell extension
  [Rounded Window Corners Reborn](https://extensions.gnome.org/extension/7048/rounded-window-corners-reborn/)
  can. Set it to allow-list mode (`whitelist` on) and add Tine with the window picker in its
  preferences; 15px matches Adwaita for Logseq.

## What changes

**Colours** (`theme.json`):
- Adwaita's light and dark surfaces, text and borders. The accent goes through Adwaita for Logseq's
  oklab lightness clamps, pre-computed by `scripts/accent.py` because packages take literal colours
  only.

**Text** (`global.css`):
- Adwaita Sans for the interface and pages, Adwaita Mono for code.
- Page titles and journal dates in Text Editor's softer grey. Headings teal, inline code violet,
  quote bars grey, as in GNOME Text Editor's Adwaita scheme.
- Indent guides in one neutral grey (Tine 0.10 colours them by level). Keyboard focus is a 2px
  ring in the accent colour, not WebKit's blue.

**Icons:**
- GNOME's symbolic icons, at their own 16px, in place of Tine's: toolbar, sidebars, menus, dialogs,
  Settings, references, queries, sheets, comments, date pickers, the PDF viewer and the audio player.
- Icon strengths as in GNOME Files: toolbar and dialog buttons in the full text colour, icons beside a
  label and controls on a page at 70%, unavailable ones at 30%.
- Also the symbols Tine adds inside notes: callouts, and links to PDFs, files, tweets and video
  times. Emoji and arrows you type, and page icons you set, stay as they are.
- Kept: logos (Tine, GitHub), and signs that are text, such as the › between breadcrumbs.
- [`icons/map.json`](icons/map.json) lists every icon in Tine's source and what becomes of it. See
  [Updating the icons](#updating-the-icons).

**Toolbar:**
- A flat header bar in the page's own colour, with no bottom line.
- Window controls are GNOME's round 24px buttons, close only, with GTK's own close icon.
- The workspace picker is a small outlined "W" at the toolbar's left end, drawn, coloured and spaced
  like the toolbar's other icons, whether the left sidebar is open or closed (the mobile drawer
  keeps Tine's layout). Once you customize the toolbar (Tine 0.10), it goes where you put it.
- The ⋯ menu's button is GNOME's `view-more` icon. That menu, the workspace menus and the page and
  block menus look like libadwaita's popover menus.
- No light/dark switch in the toolbar or its narrow-window menu: GNOME apps follow the system
  style. Switch with `t t` or in Settings.
- Tab titles at 11pt, the interface size (Tine uses 13px). Tab close buttons are libadwaita's flat
  24px circle, shown on the selected tab and on hover.

**Left sidebar**, laid out like Adwaita for Logseq's, which follows GNOME Files:
- The graph picker is the sidebar header bar's title: flat, centred, bold, with GTK's `pan-down`
  arrow. It stays put while the sidebar scrolls, and lines up with the toolbar's buttons.
- Files-style rows: 36px, 9px radius, 11pt regular, 16px icons at 70% opacity.
- Rows sit 12px in from the sidebar's edge. The scrollbar sits at the sidebar's right edge, as in
  the main view, with a gutter so it doesn't cover the rows, even when it widens on hover.
- Journals and All pages first, then Open tabs, Favorites, Recent and Namespaces, with mixed-case
  headings and a chevron that turns when a section collapses.
- Page icons on All pages and the Recent rows. Favorites get a monochrome outline star in place of
  the yellow emoji, in the same column as the other icons.
- Open tabs (shown with two or more tabs) get the Recent rows' page icon, and each row's ✕ is the
  tab strip's flat 24px close button.
- Namespaces: rows like Recent's, with GTK's expander arrows, and the page icon on pages that have
  nothing below them.
- No ✕ beside the graph title (Tine 0.10): the toolbar's sidebar button closes the sidebar.
- "+ New group" slides and fades in only while the pointer (or keyboard focus) is in Favorites;
  always shown on touch screens.
- Only the page list scrolls: the graph title stays at the top, and New page stays at the bottom.
- libadwaita's undershoot shadow (a 1px line and a 4px fade) at whichever end of the list has more
  to scroll to, as GNOME's sidebars draw it.
- Flat buttons (New page), with no outlines. The sidebar meets the page with a dark shade instead of
  a light line.

**Page:**
- The favourite star sits right after the page title, with Share and ⋯ after it, as flat 30px icon
  buttons level with the middle of the title's letters. A long title wraps beside them instead of
  pushing them onto a line of their own. On journals they follow the carry buttons.
- A pinned parent row (shown while you scroll a block's children) takes the colour of the reference
  card or embed it sits in.
- All pages scrolls with the page, not in a box of its own; the column headings stay in view.
- The Table button sits in the Linked References heading, the section it changes, and is hidden on
  pages with no references. A favourite's star is filled in the text colour,
  not yellow.

**Right sidebar:**
- No pane header: the "Sidebar" label and its ✕ repeated the toolbar's sidebar button. Its menu
  (collapse, expand and close all) goes with it; each item's ⋯ still has "Close others" and
  "Collapse others".
- Items as a flat list with separators, on the page background, with no line against the main
  view; GTK's expander arrows (`pan-end`/`pan-down`, 16px).
- Each item's ⋯ and ✕ are flat 24px circles with GNOME's `view-more` and `window-close` icons,
  shown on hover or keyboard focus (always on touch screens).

**Dialogs:**
- The ✕ of Settings and the share dialogs is a flat 24px circle with GNOME's `window-close` icon,
  like the tab and right-sidebar buttons. Settings' maximize button gets GNOME's
  `window-maximize` icon, and `window-restore` while maximized.

**Motion:**
- Both sidebars slide in when they open (250ms), pushing the page aside, like libadwaita's split
  views. Reduced motion turns this off.

## Known limits

These need changes in Tine itself, proposed upstream. Two are fixed in Tine 0.10.0-beta.1, not yet
in a stable release:

| What | Why CSS can't do it | Upstream |
|---|---|---|
| Sidebars close instantly | Tine removes a sidebar from the page the moment it closes, so there's nothing left to animate | [tine#806](https://github.com/martinkoutecky/tine/issues/806) |
| The sidebar's header row can't be grabbed to move the window | Tine marks drag areas with an HTML attribute in its code, which CSS can't add | [tine#815](https://github.com/martinkoutecky/tine/issues/815), fixed in 0.10.0-beta.1 |
| Ctrl+Q doesn't quit (use Alt+F4) | Tine has no quit command to bind | [tine#805](https://github.com/martinkoutecky/tine/issues/805), fixed in 0.10.0-beta.1 |

Also:
- **Scrollbars appear when the pointer moves**, not only while scrolling, and widen on hover. That
  is WebKitGTK's overlay scrollbar; CSS can't change when it shows, and sizing it would turn it into
  a classic bar that takes up room. (Logseq, on Chromium, only shows them while scrolling.)
- **Section headings** are re-cased from Tine's upper-case strings ("FAVORITES" → "Favorites"). For
  a language where lower-casing changes meaning, remove that rule.
- **The toolbar's workspace picker is partly an overlay.** With the left sidebar open, Tine draws
  the picker only in the sidebar, so the theme lifts that one onto the toolbar and keeps a fixed
  30px slot for it. It appears at its place as the sidebar starts sliding in.
- **The heading above the references table is always English** ("Linked References"): Tine shows none
  there, and CSS can't translate it. Moving the Table button there needs CSS anchor positioning; on
  an older WebKitGTK it stays in the title row.
- **The light/dark button is found by its tooltip** ("Toggle theme (t t)", and Tine's Chinese
  one); if Tine rewords it, the button comes back.
- **Not ported from Adwaita for Logseq:** the merged headerbar, the ☰ app menu and the search button
  in the sidebar header. They would need markup Tine doesn't have.

## Changing the accent

```bash
scripts/accent.py teal        # any GNOME accent name, or a hex colour like '#3584e4'
```

It prints the five accent tokens for both modes. Paste them into `theme.json` and install the
package again: one with the same `id` and `version` replaces the installed copy. `global.css` has no
accent colours of its own.

## Updating the icons

`global.css` ends with a generated part: the icons as masks for Tine's SVGs, and small fonts for the
symbols Tine types as characters. After a Tine update:

```bash
scripts/icon-audit.py ~/path/to/tine   # what is new, changed or gone since icons/map.json
scripts/icons.py                       # rewrite the generated part (needs fontTools)
```

An icon that Tine redraws shows as Tine's own until `map.json` knows it, never as a wrong one.

## How it was checked

- `theme.json` passes Tine's own checker (`npm run theme:check -- <folder>` in a Tine clone).
- Sizes were measured in screenshots against GNOME Files at the same scale: text width and height,
  icon height and row spacing.
- Icons: `scripts/icon-audit.py` accounts for every icon in Tine's source, and each screen that Tine's
  demo graph can show was searched for leftovers in WebKitGTK, in light, dark and at 800px.
- Alignment was measured with element positions read in Tine's developer tools (Ctrl+Shift+J).

## License

MIT, see [LICENSE](LICENSE). `global.css` and `icons/` hold GNOME's symbolic icons, from
adwaita-icon-theme 49.0 (LGPL-3.0-only or CC-BY-SA-3.0, GNOME Project) and GNOME's
[icon-development-kit](https://gitlab.gnome.org/Teams/Design/icon-development-kit) (CC0); LICENSE
lists each.

GNOME is a trademark of the GNOME Foundation. This theme is designed for use with GNOME but is not
affiliated with or endorsed by the GNOME Foundation or the GNOME Project.
