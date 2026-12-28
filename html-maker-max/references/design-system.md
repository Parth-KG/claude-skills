# Design system

The look is a **fixed spine + a per-topic skin**. The spine never changes, so
every page reads as one family. The skin is a small set of variables you retint
to fit the subject, so pages don't feel like clones.

## What is fixed (do not change per page)
- **Fonts.** Display = Space Grotesk (or Fraunces for an editorial report).
  Body = IBM Plex Sans. Mono = JetBrains Mono. Always keep the system fallback
  after each in the `--disp/--sans/--mono` stacks — that is what makes the
  offline promise real.
- **Structure.** Collapsible sidebar with counts + scrollspy + sidebar filter +
  mobile drawer + scroll-progress bar + reveal-on-scroll, **plus the tracker**:
  sticky toolbar (search, level toggles, jump menu, show-all / collapse-all,
  progress bar), overview dashboard (distribution bar, section map, full index),
  topic sections (intro, signals, level split, mini-index, next link) and item
  cards. All of it is wired in `assets/scaffold.html`.
- **The recipe.** Corner radial glows + a masked grid texture + the component
  base classes. Already in the scaffold.
- **Measure.** Running text stops at `--measure` (68ch); tables, code and
  figures use the full 900px column.

## What you retint per topic (the skin)
In `:root`: `--accent`, `--accent-2`, `--accent-3`, and optionally the four
`--bg*` values. In `body.light`: the same three accents, darkened for a white
background — **retint both blocks together**, or light mode keeps the old hue.
Glows and gradients reference the accents via `color-mix`, so they follow.

Give the page a **named aesthetic** in one line before you build ("online judge
after midnight", "engineering blueprint", "terminal / systems log") — it keeps
choices coherent.

## Colour roles — the rule that keeps a tracker readable
A tracker page uses colour to *encode* three things. Each role owns its hues:

| Role | Tokens | Means |
|---|---|---|
| Level | `--lv1` `--lv2` `--lv3` | difficulty / priority / impact, and nothing else |
| State | `--accent` | done, selected, focused, the progress bar |
| Syntax | `--tk-*` | token type inside code only |

**Keep `--accent`'s hue well away from the three level hues** (roughly 40°+).
If "done" were green and "Easy" were green, a ticked Hard problem and an
unticked Easy one would look alike. `--accent-2/-3` are garnish (glows, the
recall bulb, pitfall markers) and may sit nearer a level hue.

Default level trio, **traffic** (green → amber → rose):
```
dark : --lv1:#46d9a0; --lv2:#f5bd52; --lv3:#ff7089;
light: --lv1:#0b8f5f; --lv2:#9a6400; --lv3:#cc2f4f;
```
Alternate trio, **cool**, for pages whose accent is green, amber or teal (sky → violet → rose):
```
dark : --lv1:#5cc8ff; --lv2:#b58cff; --lv3:#ff6f91;
light: --lv1:#0a6fa8; --lv2:#6f3fc4; --lv3:#c42b56;
```

## Ready-made vibes
Pick the closest to the subject, or use them as a starting point. Each lists
its dark accents, its light accents, and which level trio it pairs with.

**Default: online judge / study kit** — periwinkle + orchid + cyan on ink. Traffic levels.
```
--bg:#090a11; --bg-2:#0d0f19; --panel:#121524; --panel-2:#181c2e;
--accent:#93a3ff; --accent-2:#d48cff; --accent-3:#63d2ff;
light: --accent:#4a5bd4; --accent-2:#9b44c9; --accent-3:#0a7fae;
```

**AI / ML / data** — violet + cyan on deep indigo-black. Traffic levels.
```
--bg:#080711; --bg-2:#0c0b1a; --panel:#100e22; --panel-2:#15122c;
--accent:#8b7bff; --accent-2:#22d3ee; --accent-3:#f472b6;
light: --accent:#5a48d6; --accent-2:#0b7f99; --accent-3:#be2f7c;
```

**Product / marketing / startup** — electric blue + coral. Traffic levels.
```
--bg:#0a0c14; --bg-2:#0e1220; --panel:#12182a; --panel-2:#182036;
--accent:#4f7cff; --accent-2:#ff7a59; --accent-3:#34d399;
light: --accent:#2f5be0; --accent-2:#c9502f; --accent-3:#12825a;
```

**Clinical / medical / research** — teal + magenta on near-black. **Cool levels** (teal accent vs green Easy).
```
--bg:#06080c; --bg-2:#0a0e15; --panel:#0d131c; --panel-2:#111a26;
--accent:#2fe3c4; --accent-2:#ff4d9d; --accent-3:#8b7bff;
light: --accent:#0b8a76; --accent-2:#c8286f; --accent-3:#5b49d6;
```

**Engineering / blueprint / architecture** — amber + cyan on ink. **Cool levels** (amber accent vs amber Medium).
```
--bg:#07090f; --bg-2:#0b0e16; --panel:#0e131f; --panel-2:#131a28;
--accent:#ffb454; --accent-2:#38bdf8; --accent-3:#a78bfa;
light: --accent:#a8620a; --accent-2:#0a73a8; --accent-3:#6d4fd0;
```

**Systems / terminal / backend / security** — green + amber on black. **Cool levels** (green accent vs green Easy).
```
--bg:#050806; --bg-2:#08110b; --panel:#0b1710; --panel-2:#0f1f16;
--accent:#4ade80; --accent-2:#fbbf24; --accent-3:#22d3ee;
light: --accent:#15803d; --accent-2:#a16207; --accent-3:#0e7490;
```

**Editorial / report / long-form** — pair with Fraunces display; single warm
accent, quieter glows, more whitespace. **Cool levels** (gold accent vs amber Medium).
```
--bg:#0b0a0e; --bg-2:#100e14; --panel:#15121b; --panel-2:#1b1723;
--accent:#e0a866; --accent-2:#c9788a; --accent-3:#9a8cc7;
light: --accent:#94601f; --accent-2:#a44a60; --accent-3:#5f4fa3;
```
Set `--disp:'Fraunces',Georgia,'Times New Roman',serif;` and swap the Google
Fonts `<link>` family to `Fraunces:opsz,wght@9..144,400;9..144,600;9..144,900`.

## Syntax colours
`scripts/highlight.py` emits `tk-kw tk-fn tk-cls tk-ty tk-dec tk-str tk-num
tk-com tk-bi tk-self`. The scaffold colours them with `--tk-*` in both themes;
the defaults are tuned for contrast on the panel colours and rarely need
touching. If a vibe's background drifts far from ink (a green-black terminal),
check comments (`--tk-com`) and strings stay readable — those wash out first.

## Light mode
Every page ships a theme toggle in the sidebar header; the choice persists in
`localStorage` (skipped silently where storage is blocked). Dark is the
default; add `light=True` to `new_page()` (or `class="light"` on `<body>`) to
open light. Flip the toggle on the finished page and look at body links, the
active nav link, inline `<code>`, the level pills and the progress bar — those
are where a mistuned accent shows first. Darken a washed-out accent 10–15%
rather than dropping light mode.

## Deriving a new vibe
Keep the fonts and structure, choose a near-black background in the `#05–0E`
range, pick **two accent hues** that suit the subject's mood plus a third for
variety, write the light-mode trio next to them, then check the lead accent
against the level trio and switch to the cool trio if they collide.

## Taste guardrails
- Two accents carry a page; a third is a garnish. More than three reads noisy.
- Glows are atmosphere, not spotlights — keep them soft and in the corners.
- The grid texture should be barely there. If you notice it, it's too strong.
- Generous line-height and whitespace. Let sections breathe.
- Colour that encodes something earns more hues than colour that decorates —
  and each encoded meaning gets its own hues.
