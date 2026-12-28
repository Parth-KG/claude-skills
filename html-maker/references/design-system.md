# Design system

The look is a **fixed spine + a per-topic skin**. The spine (Catppuccin
colours, the digit page's fonts and structure) never changes, so every page
reads as one family. The skin is three accent choices, made from Catppuccin's
own colours, so pages don't feel like clones.

## What is fixed (do not change per page)

- **Colours: Catppuccin.** Mocha is the dark default; Latte is the light
  theme the sidebar toggle switches to. All 26 colours of each flavour are on
  `body` as `--ctp-<name>` (official values, `@catppuccin/palette` 1.8.0), and
  the role tokens components use (`--bg`, `--panel`, `--ink*`, `--line*`,
  `--ok`, `--warn`, `--bad`, `--num`) point at them. Because the tokens sit on
  `body` and Latte overrides the `--ctp-*` values on `body.light`, every role
  and every accent follows the theme flip with no extra CSS. **Never declare
  tokens on `:root`:** a custom property resolves its `var()` where it is
  declared, so `:root` tokens freeze at Mocha and the toggle breaks (the
  checker fails it).
- **Fonts (from the digit page).** Display = Space Grotesk. Body = IBM Plex
  Sans. Mono = JetBrains Mono. Maths = Newsreader (`--math`: equations, inline
  `.mi` variables, key results). Fraunces stays available for an editorial
  report. Always keep the system fallback after each family; that is what
  makes the offline promise real.
- **Structure (from the digit page).** Sidebar with a brand mark (two signal
  dots), title + mono subtitle, theme toggle, live filter, optional group
  labels, links with optional 16px stroke icon and a trailing number, a
  glowing active bar, and a sidebar footer for the page's vital statistics.
  Hero with a pill eyebrow (live dot), a large H1 whose key phrase can take
  the accent gradient (`<span class="nm">`), and meta pills. Each section
  opens with a `.sec-head`: index · group · hairline · meta, then the H2 and
  a lead. Plus scrollspy, mobile drawer, scroll-progress bar,
  reveal-on-scroll, print and reduced-motion handling. All in
  `assets/scaffold.html`.
- **The recipe.** Soft corner glows from the first two accents, a barely-there
  masked grid, generous spacing.

Language mode has its own spine (exam-booklet column, Latte first); see
`language.md`.

## What you retint per topic (the skin)

Edit only the three accent lines in the scaffold's `body{}` token block, and
only with Catppuccin names:
```css
--accent:var(--ctp-sapphire); --accent-2:var(--ctp-pink); --accent-3:var(--ctp-mauve);
```
Roles, which the explainer kit relies on:
- `--accent`: the forward or primary signal. Links, active nav, code-card
  calls, the first chart series, the "forward" direction.
- `--accent-2`: the counter-signal. Gradients, errors, the reverse direction,
  the key-result callout.
- `--accent-3`: the bridge. Maths, inline code, types, the project's own
  functions.

Keep `--ok` (green), `--warn` (yellow), `--bad` (red) and `--num` (peach) for
their meanings and don't spend them as accents, or a "positive" number and a
decorative heading become indistinguishable.

Give the page a **named aesthetic** in one line before you build ("oscilloscope
duotone", "engineering blueprint", "terminal / systems log"); it keeps the
choices coherent.

## Ready-made Catppuccin skins

| Subject | Aesthetic | `--accent` | `--accent-2` | `--accent-3` |
|---|---|---|---|---|
| ML / AI / maths / code walkthroughs (**default**) | oscilloscope duotone | `sapphire` | `pink` | `mauve` |
| Clinical / medical / research | lab at night | `teal` | `pink` | `lavender` |
| Engineering / architecture | blueprint | `blue` | `peach` | `lavender` |
| Systems / terminal / security / backend | systems log | `green`* | `yellow`* | `sky` |
| Product / startup / marketing | launch deck | `blue` | `peach` | `teal` |
| Data / analytics / finance | instrument panel | `sky` | `mauve` | `peach`* |
| Editorial / report / long-form | quiet page (Fraunces display) | `rosewater` | `maroon` | `lavender` |
| Biology / chemistry / nature | specimen drawer | `teal` | `flamingo` | `blue` |

\* The marked choices reuse a meaning colour as an accent. That is fine for
those subjects (a terminal *is* green), but then don't also use `--ok`,
`--warn` or `--num` for meaning on that page; say it in words instead.

For **Fraunces** on an editorial report, set
`--disp:'Fraunces',Georgia,'Times New Roman',serif;` and add
`Fraunces:opsz,wght@9..144,400;9..144,600;9..144,900` to the font link.

## Light mode (Latte)

Dark (Mocha) is the default; add `class="light"` to `<body>` to make a page
open light. The choice persists in `localStorage`, guarded so that `file://`
pages in strict browsers still toggle, they just don't remember.

Latte's accents are deeper than Mocha's, so they read on the light base.
Still flip the toggle once on the finished page and look at body links, the
active nav link, inline `<code>`, `.libtok` calls and filled badges. Pink,
yellow and peach are the weakest as *text* on Latte: keep them for glows,
fills and borders, not small text.

## Off-palette vibes (only when the user asks)

The pre-Catppuccin skins (teal + magenta on near-black, amber + cyan on ink,
green + amber on black, violet + cyan on indigo-black, electric blue + coral,
warm editorial) are retired as defaults. If the user asks for one, or for any
non-Catppuccin colour, write the hex values over the role and accent lines in
the `body{}` block **and** add matching, 10–15% darker values in `body.light`,
because raw hex does not re-map on its own.

## Notebook theme

The optional Notebook theme in SKILL.md is the one built-in exception: it
swaps palette and fonts together for long-form reading. Apply it by replacing
the `body{}` and `body.light{}` token blocks, never by adding a `:root` block.

## Taste guardrails

- Two accents carry a page; the third is a garnish. More than three reads as noise.
- Glows are atmosphere, not spotlights: soft and in the corners.
- The grid texture should be barely there. If you notice it, it's too strong.
- Animation explains or it goes: the flowing wires show direction, the drawing
  chart shows a trend arriving. The only loops are those wires and the hero's
  live dot; add no others. All of it stops under reduced motion.
- Generous line-height and whitespace. Let sections breathe.
