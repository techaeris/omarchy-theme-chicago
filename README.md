<div align="center">

<img src="assets/chicago-banner.jpg" alt="Chicago — Architectural Steel & Stone Theme for Omarchy 4.6+ Banner" width="100%" />

# Chicago — Architectural Steel & Stone for Omarchy

**A matte structural-steel, carved pre-1960s limestone, river-sunset terracotta & municipal-blue theme for Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-e2714a?style=for-the-badge&labelColor=141924)](https://omarchy.org/)
[![Mode: Dark](https://img.shields.io/badge/Mode-Dark-d8d9d4?style=for-the-badge&labelColor=141924)](#color-palette--architectural-steel--stone)
[![Hyprland](https://img.shields.io/badge/Hyprland-Wayland-41829e?style=for-the-badge&labelColor=141924)](https://hyprland.org/)
[![Strata](https://img.shields.io/badge/Strata%20%26%20Flea-Quattro%20Sync-e59b48?style=for-the-badge&labelColor=141924)](#what-is-themed)
[![License: MIT](https://img.shields.io/badge/License-MIT-5c8c72?style=for-the-badge&labelColor=141924)](LICENSE)

<br />

### Quick One-Line Install (Omarchy 4.6+)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-chicago
```

</div>

---

## Overview

**Chicago — Architectural Steel & Stone** (`chicago`) is a dark architectural desktop theme for **Omarchy 4.6+**—grounded in deep matte Hancock structural steel, carved pre-1960s limestone greys, warm river sunset terracotta, and municipal Chicago flag blue. Every color in [`colors.toml`](colors.toml) is contrast-validated via `omarchy agent look theme` for effortless readability on **Midnight River** (`#141924`) and **Hancock Steel** (`#1c1e24`)—anchored by **Riveted Beam** (`#2a2f3a`), **Dark Iron** (`#3a3e47`), **Carved Limestone Light** (`#d8d9d4`), **Daylight Stone** (`#f0f0ec`), **Limestone Grey** (`#9ca1a8`), **River Sunset / Chicago Star Terracotta** (`#e2714a` / `#f08660`), **Brass Glow** (`#e59b48` / `#f2b063`), and **Municipal Blue** (`#41829e` / `#5a9cb8`), complemented by muted architectural semantics (**Oxidized Copper** `#5c8c72`, **Dusk Plum** `#966b85`, and **Lake Michigan Teal** `#4e96a3`).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so both `omarchy-theme-install` and `./install.sh` apply cleanly without dropped files.

### What Is Themed

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives Hyprland `45deg` active border gradients (`River Sunset → Brass Glow → Municipal Blue`), inactive borders (`Dark Iron`), **Ghostty**, **Alacritty**, **Foot**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and RGB keyboard backlighting directly via Omarchy's template engine.
- **Omarchy 4.6 Shell & Waybar ([`shell.toml`](shell.toml), [`waybar.css`](waybar.css)):** Skins the top bar, app launcher, Omarchy menu, notifications, OSD, polkit dialogs, background picker, and lockscreen with Midnight River & Hancock Steel surfaces, Riveted Beam selections, and River Sunset / Municipal Blue focus rings.
- **System Monitors, Browsers & Icons ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme)):** Dedicated Architectural Steel & Stone graphs for `btop`, matching Chromium/Helium browser chrome (`20,25,36`), and `Yaru-red` icon tinting.
- **GTK 3 & GTK 4 ([`gtk.css`](gtk.css) + [`hooks/60-gtk-css-sync`](hooks/60-gtk-css-sync)):** Cohesive Midnight River views, Hancock Steel sidebars & headers, Riveted Beam selections, and River Sunset accents across GTK 3 & GTK 4 apps.
- **File Managers (Strata & Flea):** Live **Omarchy Quattro** theme sync out of the box for both **Strata** and **Flea**, plus a standalone [`strata.toml`](strata.toml) custom palette for Strata's theme library.
- **28 Native `2880x1800` WebP Wallpapers (0% Distortion, Stripped Metadata):** 22 alternating Hancock Steel & Limestone Technical Plates (`chi_01`–`chi_22`) + 6 full-width centered Showcase hero variants (`chi_23`–`chi_28`), framed by subtle outer Hancock X-braced dark steel perimeter rails (zero bars ever crossing over photographs) and exact `#141924` outer margins for seamless multi-monitor edge extension via [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh).
- **Custom Cursor Pack ([`cursors/Chicago-Star/`](cursors/Chicago-Star/)):** Dual multi-size XCursor (`24`, `32`, `48` px, 94 symlinks/aliases) + native SVG Hyprcursor (`24` `.hlc` archives) featuring a crisp **6-pointed Chicago municipal star / dark-steel pointer** accented in River Sunset (`#e2714a`) and Municipal Blue (`#41829e`), plus an **8-frame rotating 6-pointed star / architectural compass wait spinner**.
- **Fastfetch Layout ([`fastfetch/`](fastfetch/)):** Minimal geometric Chicago skyline / Hancock X-brace & 4-star ASCII emblem ([`fastfetch/chicago.txt`](fastfetch/chicago.txt)) and themed [`fastfetch/config.jsonc`](fastfetch/config.jsonc).
- **2 Lockscreen Explorer QML Presets ([`lock-designs/ChicagoSteel.qml`](lock-designs/ChicagoSteel.qml) & [`lock-designs/ChicagoSkyline.qml`](lock-designs/ChicagoSkyline.qml)):** Centered carved-limestone clock framed by Hancock-style X-braced corner brackets and the 4 Chicago stars on Midnight River (`ChicagoSteel.qml`) and asymmetric side-aligned architectural elevation readout with River Sunset & Municipal Blue accents (`ChicagoSkyline.qml`).

---

## Desktop Showcase

<div align="center">
  <img src="preview.png" alt="Chicago — Architectural Steel & Stone Desktop Showcase" width="100%" />
  <br />
  <em>Omarchy 4.6 desktop featuring Plate 01 (875 N Michigan // X-Brace), themed shell bar, Chicago fastfetch layout, and Architectural Steel &amp; Stone UI chrome</em>
</div>

---

## Wallpaper Collection (`2880x1800` WebP • Zero Distortion)

All **28 master wallpapers** in [`backgrounds/`](backgrounds/) are rendered at native `2880x1800` (16:10) as crisp WebP (`-quality 82`, stripped metadata) with strict aspect-ratio containment (zero cropping or stretching), a **Midnight River** (`#141924`) & **Hancock Steel** (`#1c1e24`) architectural drafting canvas, subtle Hancock-style X-braced dark steel framing strictly on the outer perimeter rails (never crossing over photographs), carved limestone typography, the Chicago municipal 6-pointed star motif, and exact `#141924` outer 48px margins for seamless multi-monitor edge extension.

| Plate 01 — 875 N Michigan // X-Brace (Left) | Plate 02 — Chicago River Dusk Canyon (Right) |
| :---: | :---: |
| [![Plate 01 Hancock X-Brace](assets/preview-offset-01.webp)](backgrounds/chi_01_hancock_steel_xbrace_left.webp) | [![Plate 02 River Canyon Dusk](assets/preview-offset-02.webp)](backgrounds/chi_02_river_canyon_dusk_right.webp) |

| Plate 13 — Carved Limestone Crown (Left) | Plate 24 — Chicago River Dusk Showcase (Centered) |
| :---: | :---: |
| [![Plate 13 Carved Limestone Crown](assets/preview-offset-13.webp)](backgrounds/chi_13_carved_limestone_crown_left.webp) | [![Plate 24 River Dusk Showcase](assets/preview-showcase-24.webp)](backgrounds/chi_24_showcase_river_canyon_dusk.webp) |

<details>
<summary><strong>View All 28 Wallpaper Plates (22 Offset Technical Plates + 6 Centered Showcase Hero Shots)</strong></summary>

#### Offset Architectural Steel & Stone Technical Plates (`chi_01`–`chi_22`, Alternating Left / Right)

1. [`chi_01_hancock_steel_xbrace_left.webp`](backgrounds/chi_01_hancock_steel_xbrace_left.webp) — 875 N Michigan // X-Brace (Offset Left)
2. [`chi_02_river_canyon_dusk_right.webp`](backgrounds/chi_02_river_canyon_dusk_right.webp) — Chicago River Dusk Canyon (Offset Right)
3. [`chi_03_cloud_gate_twilight_left.webp`](backgrounds/chi_03_cloud_gate_twilight_left.webp) — Millennium Park Cloud Gate (Offset Left)
4. [`chi_04_bascule_truss_monochrome_right.webp`](backgrounds/chi_04_bascule_truss_monochrome_right.webp) — Bascule Steel Truss Span (Offset Right)
5. [`chi_05_midnight_river_nocturne_left.webp`](backgrounds/chi_05_midnight_river_nocturne_left.webp) — Midnight River Nocturne (Offset Left)
6. [`chi_06_chicago_theatre_marquee_right.webp`](backgrounds/chi_06_chicago_theatre_marquee_right.webp) — State Street Marquee (Offset Right)
7. [`chi_07_flamingo_federal_plaza_left.webp`](backgrounds/chi_07_flamingo_federal_plaza_left.webp) — Federal Plaza Stabile (Offset Left)
8. [`chi_08_raised_bascule_bridge_right.webp`](backgrounds/chi_08_raised_bascule_bridge_right.webp) — Raised Bascule Drawbridge (Offset Right)
9. [`chi_09_wells_street_iron_bridge_left.webp`](backgrounds/chi_09_wells_street_iron_bridge_left.webp) — Wells Street Elevated Iron (Offset Left)
10. [`chi_10_marina_city_cylinders_right.webp`](backgrounds/chi_10_marina_city_cylinders_right.webp) — Marina City Twin Towers (Offset Right)
11. [`chi_11_marina_monochrome_study_left.webp`](backgrounds/chi_11_marina_monochrome_study_left.webp) — Marina Corbels Study (Offset Left)
12. [`chi_12_madison_street_bridge_right.webp`](backgrounds/chi_12_madison_street_bridge_right.webp) — Madison Street Crossing (Offset Right)
13. [`chi_13_carved_limestone_crown_left.webp`](backgrounds/chi_13_carved_limestone_crown_left.webp) — Carved Limestone Crown (Offset Left)
14. [`chi_14_river_corridor_twilight_right.webp`](backgrounds/chi_14_river_corridor_twilight_right.webp) — River Corridor Twilight (Offset Right)
15. [`chi_15_stone_and_curtain_wall_left.webp`](backgrounds/chi_15_stone_and_curtain_wall_left.webp) — Stone & Curtain Wall (Offset Left)
16. [`chi_16_st_regis_steel_wave_right.webp`](backgrounds/chi_16_st_regis_steel_wave_right.webp) — Undulating Glass & Steel (Offset Right)
17. [`chi_17_river_sunset_reflection_left.webp`](backgrounds/chi_17_river_sunset_reflection_left.webp) — River Sunset Reflection (Offset Left)
18. [`chi_18_lasalle_street_canyon_right.webp`](backgrounds/chi_18_lasalle_street_canyon_right.webp) — LaSalle Financial Canyon (Offset Right)
19. [`chi_19_wrigley_clock_tower_left.webp`](backgrounds/chi_19_wrigley_clock_tower_left.webp) — Wrigley Terracotta Spire (Offset Left)
20. [`chi_20_michigan_avenue_towers_right.webp`](backgrounds/chi_20_michigan_avenue_towers_right.webp) — Michigan Avenue Bridge (Offset Right)
21. [`chi_21_loop_nocturne_corridor_left.webp`](backgrounds/chi_21_loop_nocturne_corridor_left.webp) — Loop Nocturne Corridor (Offset Left)
22. [`chi_22_mies_steel_limestone_right.webp`](backgrounds/chi_22_mies_steel_limestone_right.webp) — Structural Steel & Stone (Offset Right)

#### Centered Showcase Variants (`chi_23`–`chi_28`, Landscape Hero Shots)

23. [`chi_23_showcase_hancock_xbrace.webp`](backgrounds/chi_23_showcase_hancock_xbrace.webp) — Showcase: 875 N Michigan // X-Brace
24. [`chi_24_showcase_river_canyon_dusk.webp`](backgrounds/chi_24_showcase_river_canyon_dusk.webp) — Showcase: Chicago River Dusk Canyon
25. [`chi_25_showcase_cloud_gate_twilight.webp`](backgrounds/chi_25_showcase_cloud_gate_twilight.webp) — Showcase: Millennium Park Cloud Gate
26. [`chi_26_showcase_bascule_truss.webp`](backgrounds/chi_26_showcase_bascule_truss.webp) — Showcase: Bascule Steel Truss Span
27. [`chi_27_showcase_midnight_river.webp`](backgrounds/chi_27_showcase_midnight_river.webp) — Showcase: Midnight River Nocturne
28. [`chi_28_showcase_chicago_theatre.webp`](backgrounds/chi_28_showcase_chicago_theatre.webp) — Showcase: State Street Marquee

</details>

---

## Color Palette — "Architectural Steel & Stone"

All foreground and semantic accent colors are contrast-validated on **Midnight River** (`#141924`) via `omarchy agent look theme` (`problems: none`).

| Role | Name | Hex | Contrast on `#141924` |
| :--- | :--- | :---: | :---: |
| Background (`color0`) | Midnight River | `#141924` | — |
| Dark / Secondary Surface | Hancock Steel | `#1c1e24` | — |
| Selection Background | Riveted Beam | `#2a2f3a` | — |
| Raised Surface (`color8`) | Dark Iron | `#3a3e47` | — |
| Foreground (`color7`) | Carved Limestone Light | `#d8d9d4` | `12.39:1` (AAA) |
| Bright Foreground (`color15`) | Daylight Stone | `#f0f0ec` | `15.39:1` (AAA) |
| Muted | Limestone Grey | `#9ca1a8` | `6.76:1` (AA+) |
| Dark Foreground | Weathered Mortar | `#7d848f` | `4.66:1` (AA) |
| Primary Accent (`color1` / `color9`) | River Sunset / Chicago Star Terracotta | `#e2714a` / `#f08660` | `5.61:1` / `6.94:1` (AA+) |
| Secondary Accent (`color3` / `color11`) | Brass Glow | `#e59b48` / `#f2b063` | `7.63:1` / `9.35:1` (AAA) |
| Blue (`color4` / `color12`) | Municipal Blue | `#41829e` / `#5a9cb8` | `4.11:1` / `5.76:1` (AA) |
| Green (`color2` / `color10`) | Oxidized Copper / Patina | `#5c8c72` / `#73a68a` | `4.56:1` / `6.32:1` (AA+) |
| Magenta (`color5` / `color13`) | Dusk Plum | `#966b85` / `#b0839e` | `3.97:1` / `5.51:1` (AA) |
| Cyan (`color6` / `color14`) | Lake Michigan Teal | `#4e96a3` / `#66b0bd` | `5.20:1` / `7.13:1` (AA/AAA) |

---

## Installation

### Option 1: Omarchy CLI (Recommended)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-chicago
```

### Option 2: Manual / Full Local Install (Includes Multi-Monitor Adapter, GTK Hook & Strata Palette)

```bash
git clone https://github.com/techaeris/omarchy-theme-chicago.git
cd omarchy-theme-chicago
./install.sh
omarchy-theme-set chicago
```

### Using Tern?

This theme works automatically with **[Omarchy for Tern](https://github.com/acrogenesis/tern-omarchy)** by [@acrogenesis](https://github.com/acrogenesis). Install the plugin once inside Tern and it will sync your tabs, sidebar, cursor, selection, and all 16 ANSI colors live whenever you switch Omarchy themes:

```bash
tern plugin install github.com/acrogenesis/tern-omarchy
```

### Bundled Companion Extras

#### 1. `Chicago-Star` Custom Cursor Pack (XCursor + Hyprcursor)

<div align="center">
  <img src="assets/cursor-preview.png" alt="Chicago-Star Custom Cursor Pack Preview — Dark-Steel & 6-Pointed Chicago Star Pointer, 6-Star Reticle & 8-Frame Rotating Architectural Compass Wait Spinner" width="100%" />
  <br />
  <em>Dual multi-size XCursor (24/32/48px) &amp; native SVG Hyprcursor (<code>.hlc</code>) pack accented in River Sunset (<code>#e2714a</code>) and Municipal Blue (<code>#41829e</code>)</em>
</div>

<br />

```bash
mkdir -p ~/.local/share/icons
cp -a cursors/Chicago-Star ~/.local/share/icons/
hyprctl setcursor Chicago-Star 24
```

#### 2. Custom Chicago Fastfetch Layout

```bash
mkdir -p ~/.config/fastfetch
cp fastfetch/chicago.txt fastfetch/config.jsonc ~/.config/fastfetch/
```

#### 3. Lockscreen Explorer QML Designs (`ChicagoSteel.qml` & `ChicagoSkyline.qml`)

| Centered Steel &amp; Limestone (`ChicagoSteel.qml`) | Asymmetric Architectural Elevation (`ChicagoSkyline.qml`) |
| :---: | :---: |
| ![ChicagoSteel Lockscreen](assets/lockscreen-chicago-steel.webp) | ![ChicagoSkyline Lockscreen](assets/lockscreen-chicago-skyline.webp) |

<div align="center">
  <em>Two optional Lockscreen Explorer presets: Centered Hancock X-Braced &amp; 4-Star Steel Clock over Plate 24 (Chicago River Dusk) &amp; Asymmetric Bottom-Left Architectural Elevation HUD over Plate 20 (Michigan Avenue Bridge)</em>
</div>

<br />

```bash
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/ChicagoSteel.qml lock-designs/ChicagoSkyline.qml ~/.config/omarchy/lock-designs/
omarchy-shell lock rescanDesigns
```

#### 4. Custom ASCII Screensaver

<div align="center">
  <img src="assets/screensaver-preview.webp" alt="Chicago — Architectural Steel & Stone Custom ASCII Screensaver Preview" width="100%" />
  <br />
  <em>Custom Omarchy 4.6+ UTF-8 block-art screensaver (<code>screensaver/screensaver.txt</code>) featuring the tapered Hancock Center X-brace silhouette, four six-pointed Chicago stars, and bold <code>CHICAGO</code> wordmark sized cleanly to fit <code>80×24</code> without wrapping</em>
</div>

<br />

```bash
mkdir -p ~/.config/omarchy/branding
cp screensaver/screensaver.txt ~/.config/omarchy/branding/screensaver.txt
omarchy launch screensaver force
```

#### 5. Discord / Vencord Theme

A self-contained [`vencord.theme.css`](vencord.theme.css) theme file (compatible with **Vencord**, **Vesktop**, and **BetterDiscord**, with zero external `@import` dependencies) is included at the repository root to match **Chicago**'s architectural steel surfaces and river-sunset terracotta accents.

1. Drop [`vencord.theme.css`](vencord.theme.css) into your Discord client's `themes/` folder (for example `~/.config/vesktop/themes/`, `~/.config/Vencord/themes/`, or `~/.config/BetterDiscord/themes/`):
   ```bash
   # Example for Vesktop (adjust path for Vencord or BetterDiscord)
   mkdir -p ~/.config/vesktop/themes
   cp vencord.theme.css ~/.config/vesktop/themes/chicago.theme.css
   ```
2. Open Discord/Vesktop → **Settings → Themes** (or **Vencord → Themes**) and enable **Chicago — Architectural Steel & Stone**.

---

## License & Attribution

All theme configuration files, color palette definitions (`colors.toml`, `shell.toml`, `btop.theme`, `strata.toml`, `waybar.css`, `gtk.css`, `chromium.theme`, `icons.theme`), installation hooks (`hooks/`), wallpaper generator and multi-monitor adaptation scripts (`scripts/`), custom `Chicago-Star` cursor builder and pack (`cursors/`), Lockscreen Explorer QML presets (`lock-designs/`), `fastfetch` ASCII emblem and configuration (`fastfetch/`), and original branding artwork & Hancock steel plate overlays are released under the **[MIT License](LICENSE)**.

> **Photography Attribution Note:** Source Chicago architectural photographs featured inside the framed wallpaper plates are curated from Unsplash photographers and public web collections and remain the property of their respective creators under their original licenses.

---

<div align="center">
  <em>built by TECHAERIS</em>
</div>
