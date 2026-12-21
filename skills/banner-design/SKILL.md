---
name: "banner-design"
description: Design clean banner SVGs for READMEs, social images, GitHub or package headers, and Open Graph images, including the Spatie open-source banner style. Covers four designs (Koto Permission-Circuit, classic Laravel Permission, Spatie-style hero, centered circuit), fixed sizes plus custom size, dark and light themes, and the options of the banners generator. Use when the user asks for a banner, social image, or header, or asks to review or fix one.
metadata:
  version: "1.0.0"
---

# Banner Design

Make one self-contained SVG per banner. This is the only banner skill. Use the designs, sizes, colors, and rules below. Do not invent new layouts.

## Intake

Ask in one message. Use the default for any skipped answer.

1. **Design**: `permission-circuit` (default), `permission-classic`, `hero`, or `circuit`.
2. **Size**: `wide` 1660 x 365 (default for permission designs), `hero` 1680 x 840, `circuit` 2048 x 1170, or `custom` W x H.
3. **Theme**: `dark` (default), `light`, or both. `hero` is dark only.
4. **Title**: the main text. For `hero`, also the body text (three lines).
5. **Tagline**: one short line. Optional.
6. **Footer text**: monospace line, for example `firecracker · jailer`, `spatie.be/open-source`, or a URL. Default: none.
7. **Icon**: `terminal` (default for circuit), `shield` (default for permission-classic), or a simple generic shape. Never a real brand logo.
8. **Accent color**: default red `#E8322B` for permission-circuit and circuit, orange `#FF6B2C` for permission-classic, green `#52E8A0` for hero.
9. **Watermark**: yes or no. Default: no. If yes, add "Generated using banners.beyondco.de" in the bottom right.

Ask nothing else. If the user already answered, do not ask again.

## Designs

### 1. Permission-circuit (default, wide 1660 x 365)

This combines the Laravel Permission layout with the Koto circuit background.

Frame: full canvas, `rx="30"`, border 2 px.

Header (y 0 to 290):
- Icon: square 128 x 128, `rx="22"`, at x 446, y 82, fill `#C8282A`. Inside, a white terminal prompt: polyline (478,126) to (504,146) to (478,166), stroke 10, round caps and joins. Line from (516,170) to (548,170), stroke 10.
- Title: x 638, baseline y 170, size 66, weight 700.
- Tagline: x 640, baseline y 222, size 28.

Footer (y 290 to 365):
- Divider line at y 290, stroke 2.
- Dot pattern left: rect x 24, y 312, width 1264, height 28.
- Dot pattern right: rect x 1620, y 312, width 12, height 28.
- Accent line: rect x 1300, y 289, width 304, height 3.
- Footer text: x 1301, baseline y 331, monospace, size 22.

Background: circuit pattern (see Background) and a soft red glow behind the icon only.

### 2. Permission-classic (wide 1660 x 365)

The original Laravel Permission look.

- Frame and background: dark `#0E1119` with border `#3A3F4B`, or light `#FFFFFF` with border `#B8BDC7`.
- Glow: radial ellipse (cx 830, cy 0, rx 720, ry 270), clipped to the frame, center `#C4561F` (dark) or `#FFB98A` (light), fading to transparent.
- Icon: orange square 128 x 128, `rx="22"`, at x 446, y 82. Shield outline with a check mark inside, dark brown. Light theme: add an orange drop shadow at 0.35 opacity.
- Title: x 638, baseline y 170, size 66, weight 600. Dark `#FFE6D5`, light `#2E1407`.
- Footer: same positions as permission-circuit. Accent line `#FF6B2C`. Dots `#5A606E` (dark) or `#C4C8D0` (light). Footer text `#D8DCE4` (dark) or `#4A4F5A` (light), size 20.

### 3. Hero (1680 x 840, dark only)

Spatie web development style.

- Background `#060708`, grid lines every 229 px in `#2A2D33`, stroke 2, gold glow top right `#B8962E`, border `#3A3F46`. Frame `rx="26"`.
- Badge: rect x 128, y 96, width 248, height 106, fill `#1B6F93`. Text in it (default "SPATIE"), centered, white, bold, letter spacing 6, size 46.
- Heading: two lines at x 126, baselines y 382 and y 508. Size 150, bold, condensed (Impact or similar), white.
- Body: three lines at x 128, baselines y 608, 668, 728. Size 46, `#E8E8E8`.
- Button: rect x 1056, y 628, width 496, height 116, `rx="14"`, fill `#52E8A0`. Text centered at x 1304, baseline y 703, size 46, weight 600, `#0A0A0A`.
- Icon grid: 3 by 2 on the right (x 930 to 1520, y 150 to 530), grey `#A8A8A0`. Generic shapes only.

### 4. Circuit (2048 x 1170, centered)

Koto centered style.

- Background `#050505` dark or `#FFFFFF` light, with the circuit pattern.
- All text centered at x 1024.
- Title: baseline y 470, size 120, bold.
- Tagline: two lines, baselines y 582 and y 652, size 54.
- Command line: baseline y 772, monospace, bold, size 46, accent color, wrapped in backticks, for example `` ` koto ` ``.
- Corner mark: bracket shape in the top right, stroke 16, round joins, accent color.
- Keep the pattern behind the text. No panel or box.

## Background

### Circuit pattern (seamless tile)

- 160 x 160 tile in `<pattern patternUnits="userSpaceOnUse">`.
- Right-angle and 45-degree lines, stroke 2, round caps. Dots radius 3 at bends and line ends.
- **Seamless rule:** every line that leaves one edge must enter the opposite edge at the same position. Check all four edges. Breaks at the tile edge are the most common error.
- About 6 to 8 traces per tile, with varied lengths.

### Glow

- Radial red gradient, center opacity 0.25, fading to 0.
- In permission-circuit, keep the glow behind the icon only, about 200 px wide and 160 px tall. It must not cover the title.

### Clipping

- Clip the pattern and glow to the rounded frame.

## Colors (summary)

| Role | Dark | Light |
|---|---|---|
| Background | `#050505` (circuit) / `#0E1119` (classic) / `#060708` (hero) | `#FFFFFF` |
| Border | `#3A3F46` | `#B8BDC7` |
| Circuit lines and dots | `#353535` | `#C4C8D0` |
| Title | `#FFFFFF` | `#0A0A0A` |
| Tagline | `#B8BDC7` | `#4A4F5A` |
| Footer text | `#E8E8E8` | `#2E1407` |
| Footer dots | `#5A606E` | `#8A8F9A` |
| Accent red | `#E8322B` (line), `#C8282A` (icon) | same |

Use accent colors only where the design says so. If this table and a design section differ, use the design section.

## Sizes

- **Fixed:** permission designs 1660 x 365; hero 1680 x 840; circuit 2048 x 1170.
- **Custom W x H:** compute `s = min(W / base_width, H / base_height)` using the base size of the chosen design. Scale every position, stroke, and font size by `s`. Keep a 5% margin on the shorter side. If W / H is above 2, add space on both sides, do not stretch. If W / H is below 1.5, stack the icon above the title and center everything.

## Generator options

The banners generator (beyondcode/banners) takes these options. Support the same meaning in this skill:

| Option | Values | Default | Use in this skill |
|---|---|---|---|
| theme | `light`, `dark` | `light` | Colors |
| style | `style_1`, `style_2` | `style_1` | `style_1` = centered or left layout as in the design. `style_2` = icon top right, 60% size, opacity 0.5, rotated -12 degrees (permission-classic) |
| pattern | about 90 hero-patterns | `circuitBoard` | Only `circuitBoard` is drawn here. For another pattern, make a simple repeating SVG pattern in the same colors and say so |
| fontSize | 25px to 225px | 96px | Scale all text by the same factor used in Sizes |
| text type | plain or markdown | plain | Plain only in SVG. Escape `&`, `<`, `>` |
| description | text | empty | Tagline |
| packageManager + packageName | e.g. `composer require` + `vendor/pkg` | empty | Shown as code text, for example `composer require vendor/pkg` |
| images | logo or icon | Laravel logo | Generic icon only |
| widths, heights | 50 to 800 px | auto | Icon size |
| watermark | yes or no | no | See Intake, item 9 |

The generator renders at 2048 x 1170. Use that as the reference for scaling.

## Review checklist

Run before you present a banner:
1. Circuit lines are visible but do not compete with the title.
2. No seams where the tile repeats.
3. Footer dots are visible.
4. Footer text is at least 22 px (20 px allowed in permission-classic).
5. The glow does not cover the title or tagline.
6. In permission-circuit, the red accent appears only in the icon and the footer line.
7. Text contrast is high enough to read at phone size.

If a check fails, fix the file and check again before presenting.

## Output rules

- One `.svg` file per banner. No external images or fonts. Fallback fonts: `Helvetica, Arial, sans-serif` and `Courier New, monospace`.
- Escape `&` as `&amp;`.
- Save to `/mnt/user-data/outputs/` and present the file.
- Do not copy third-party logos or artwork. Draw generic icons instead.
- Keep the layout and sizes fixed, except for a custom size. Change only the text and the colors the user asks for.
- If the user asks for PNG or JPEG, convert the SVG and say so. Otherwise deliver SVG only.
