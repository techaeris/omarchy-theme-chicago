#!/usr/bin/env python3
"""Generate all 28 native 2880x1800 (16:10) WebP wallpapers for
"Chicago — Architectural Steel & Stone" (`chicago`) Omarchy 4.6+ theme.

Architecture:
  - Strict aspect-ratio containment: zero stretching, squishing, or cropping of
    any source photograph.
  - Midnight River (#141924) & Hancock Steel (#1c1e24) architectural plate canvas
    with faint structural drafting grid and subtle matte steel grain, smoothly
    settling to exact #141924 along the outer 48px perimeter for seamless
    multi-monitor edge extension (16:9, 21:9, 32:9, portrait) via
    scripts/adapt-wallpapers.sh.
  - Subtle Hancock-style X-braced dark steel structural framing strictly on the
    outer border/rails (zero X-bracing or bars ever crossing over photographs).
  - Carved limestone typography (#d8d9d4 / #f0f0ec / #9ca1a8) paired with the
    Chicago municipal 6-pointed star motif in River Sunset Terracotta (#e2714a)
    and Municipal Blue (#41829e).
  - 22 Offset Architectural Steel & Stone Plates (chi_01..22, Odd = Art Left,
    Even = Art Right) + 6 Centered Showcase Variants (chi_23..28) for landscape
    hero shots.
  - Output: crisp WebP (-quality 82, stripped EXIF/ICC metadata) plus optional
    README preview thumbnails and hero banner in assets/.

Usage:
  uv run --with pillow --with numpy python3 scripts/generate-wallpapers.py \
      --source-dir ./source-art \
      --output-dir backgrounds \
      --assets-dir assets
"""

from __future__ import annotations

import argparse
import concurrent.futures
import io
import math
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

WIDTH = 2880
HEIGHT = 1800
WEBP_QUALITY = 82

# Architectural Steel & Stone Palette
MIDNIGHT_RIVER = (20, 25, 36)       # #141924 — Primary background & outer 48px margin
HANCOCK_STEEL = (28, 30, 36)        # #1c1e24 — Secondary surface / recessed card
RIVETED_BEAM = (42, 47, 58)         # #2a2f3a — Selection / subtle rail fill
DARK_IRON = (58, 62, 71)            # #3a3e47 — Raised surface / structural X-brace steel
LIMESTONE_LIGHT = (216, 217, 212)   # #d8d9d4 — Primary carved limestone foreground
DAYLIGHT_STONE = (240, 240, 236)    # #f0f0ec — Bright limestone typography
LIMESTONE_GREY = (156, 161, 168)    # #9ca1a8 — Muted architectural label
WEATHERED_MORTAR = (125, 132, 143)  # #7d848f — Tertiary metadata
RIVER_SUNSET = (226, 113, 74)       # #e2714a — Primary accent / Chicago Star Terracotta
STAR_TERRACOTTA = (240, 134, 96)    # #f08660 — Bright terracotta pip
BRASS_GLOW = (229, 155, 72)         # #e59b48 — Secondary accent
MUNICIPAL_BLUE = (65, 130, 158)     # #41829e — Chicago flag blue
BRIGHT_BLUE = (90, 156, 184)        # #5a9cb8 — Bright municipal blue
OXIDIZED_COPPER = (92, 140, 114)    # #5c8c72 — Patina accent
LAKE_TEAL = (78, 150, 163)          # #4e96a3 — Lake Michigan Teal

HEX_BG = "#141924"
HEX_STEEL = "#1c1e24"
HEX_BEAM = "#2a2f3a"
HEX_IRON = "#3a3e47"
HEX_FG = "#d8d9d4"
HEX_BRIGHT = "#f0f0ec"
HEX_MUTED = "#9ca1a8"
HEX_MORTAR = "#7d848f"
HEX_SUNSET = "#e2714a"
HEX_TERRACOTTA = "#f08660"
HEX_BRASS = "#e59b48"
HEX_BLUE = "#41829e"
HEX_BRIGHT_BLUE = "#5a9cb8"
HEX_COPPER = "#5c8c72"

TITLE_MAIN = "CHICAGO"
SUBTITLE_TEXT = "ARCHITECTURAL STEEL & STONE"
COORDS_TEXT = "41.8781° N  •  87.6298° W"
BUILT_BY_TEXT = "built by TECHAERIS"


@dataclass(frozen=True)
class PlateSpec:
    plate_num: int
    slug: str
    filename: str
    layout: str  # "offset_left", "offset_right", "showcase"
    stage_label: str
    sector_code: str


PLATES: list[PlateSpec] = [
    # --- 22 Offset Architectural Steel & Stone Technical Plates (Odd = Art Left, Even = Art Right) ---
    PlateSpec(1,  "hancock_steel_xbrace_left",     "1600x900.jpg",                                         "offset_left",  "875 N MICHIGAN // X-BRACE",  "CHI-01 // STEEL"),
    PlateSpec(2,  "river_canyon_dusk_right",       "max-bender-s4I1xpX_ny8-unsplash.jpg",                  "offset_right", "CHICAGO RIVER DUSK CANYON",  "CHI-02 // DUSK"),
    PlateSpec(3,  "cloud_gate_twilight_left",      "lance-anderson-uevmkfCH98Q-unsplash.jpg",              "offset_left",  "MILLENNIUM PARK CLOUD GATE", "CHI-03 // PLAZA"),
    PlateSpec(4,  "bascule_truss_monochrome_right","andrew-seaman-lzg7pY1ZhLo-unsplash.jpg",               "offset_right", "BASCULE STEEL TRUSS SPAN",   "CHI-04 // IRON"),
    PlateSpec(5,  "midnight_river_nocturne_left",  "ozzie-stern-y_bBlfqga78-unsplash.jpg",                 "offset_left",  "MIDNIGHT RIVER NOCTURNE",    "CHI-05 // RIVER"),
    PlateSpec(6,  "chicago_theatre_marquee_right", "saketh-mD4FemXSIbI-unsplash.jpg",                      "offset_right", "STATE STREET MARQUEE",       "CHI-06 // LOOP"),
    PlateSpec(7,  "flamingo_federal_plaza_left",   "jadon-johnson-zZOh-Xk45Hc-unsplash.jpg",               "offset_left",  "FEDERAL PLAZA STABILE",      "CHI-07 // MIES"),
    PlateSpec(8,  "raised_bascule_bridge_right",   "benjamin-r-KfgmYHAG-NU-unsplash.jpg",                  "offset_right", "RAISED BASCULE DRAWBRIDGE",  "CHI-08 // SPAN"),
    PlateSpec(9,  "wells_street_iron_bridge_left", "dulcey-lima-14vRgGg4fhs-unsplash.jpg",                 "offset_left",  "WELLS STREET ELEVATED IRON", "CHI-09 // RAIL"),
    PlateSpec(10, "marina_city_cylinders_right",   "lokesh-b-masania-UkR-GE26P44-unsplash.jpg",            "offset_right", "MARINA CITY TWIN TOWERS",    "CHI-10 // 1964"),
    PlateSpec(11, "marina_monochrome_study_left",  "kimberly-heinzelmann-8CqVwNPazqY-unsplash.jpg",        "offset_left",  "MARINA CORBELS STUDY",       "CHI-11 // FORM"),
    PlateSpec(12, "madison_street_bridge_right",   "amy-vosters-5WEa6t5xAbg-unsplash.jpg",                 "offset_right", "MADISON STREET CROSSING",    "CHI-12 // WEST"),
    PlateSpec(13, "carved_limestone_crown_left",   "carson-masterson-pkXJlhe7Vbc-unsplash.jpg",            "offset_left",  "CARVED LIMESTONE CROWN",     "CHI-13 // STONE"),
    PlateSpec(14, "river_corridor_twilight_right", "clay-banks-nsAn3nSW5T0-unsplash.jpg",                  "offset_right", "RIVER CORRIDOR TWILIGHT",    "CHI-14 // LOOP"),
    PlateSpec(15, "stone_and_curtain_wall_left",   "hai-nguyen-NgGKbAqg3SQ-unsplash.jpg",                  "offset_left",  "STONE & CURTAIN WALL",       "CHI-15 // AXIS"),
    PlateSpec(16, "st_regis_steel_wave_right",     "julian-gentile-P1fSbWY4N2I-unsplash.jpg",              "offset_right", "UNDULATING GLASS & STEEL",   "CHI-16 // EAST"),
    PlateSpec(17, "river_sunset_reflection_left",  "kevin-bessat-4qfnJQg5fQc-unsplash.jpg",                "offset_left",  "RIVER SUNSET REFLECTION",    "CHI-17 // GOLD"),
    PlateSpec(18, "lasalle_street_canyon_right",   "konrad-burdyn-zvwwbaSZKKM-unsplash.jpg",               "offset_right", "LASALLE FINANCIAL CANYON",   "CHI-18 // BANK"),
    PlateSpec(19, "wrigley_clock_tower_left",      "mariah-hewines-MVtcXgm58J4-unsplash.jpg",              "offset_left",  "WRIGLEY TERRACOTTA SPIRE",   "CHI-19 // 1924"),
    PlateSpec(20, "michigan_avenue_towers_right",  "patrick-lalonde-jhdaeyF2Jvg-unsplash.jpg",             "offset_right", "MICHIGAN AVENUE BRIDGE",     "CHI-20 // MILE"),
    PlateSpec(21, "loop_nocturne_corridor_left",   "rihards-sergis-TjgddflrvFM-unsplash.jpg",              "offset_left",  "LOOP NOCTURNE CORRIDOR",     "CHI-21 // NIGHT"),
    PlateSpec(22, "mies_steel_limestone_right",    "tobias-reich-NP8yMYr0LKk-unsplash.jpg",                "offset_right", "STRUCTURAL STEEL & STONE",   "CHI-22 // MIES"),

    # --- 6 Centered Showcase Variants (Landscape Hero Shots) ---
    PlateSpec(23, "showcase_hancock_xbrace",       "1600x900.jpg",                                         "showcase", "875 N MICHIGAN // X-BRACE",  "HERO // SHOWCASE"),
    PlateSpec(24, "showcase_river_canyon_dusk",    "max-bender-s4I1xpX_ny8-unsplash.jpg",                  "showcase", "CHICAGO RIVER DUSK CANYON",  "HERO // SHOWCASE"),
    PlateSpec(25, "showcase_cloud_gate_twilight",  "lance-anderson-uevmkfCH98Q-unsplash.jpg",              "showcase", "MILLENNIUM PARK CLOUD GATE", "HERO // SHOWCASE"),
    PlateSpec(26, "showcase_bascule_truss",        "andrew-seaman-lzg7pY1ZhLo-unsplash.jpg",               "showcase", "BASCULE STEEL TRUSS SPAN",   "HERO // SHOWCASE"),
    PlateSpec(27, "showcase_midnight_river",       "ozzie-stern-y_bBlfqga78-unsplash.jpg",                 "showcase", "MIDNIGHT RIVER NOCTURNE",    "HERO // SHOWCASE"),
    PlateSpec(28, "showcase_chicago_theatre",      "saketh-mD4FemXSIbI-unsplash.jpg",                      "showcase", "STATE STREET MARQUEE",       "HERO // SHOWCASE"),
]


def resolve_font_path(candidates: list[str], fallback_pattern: str) -> str:
    for name in candidates:
        try:
            out = subprocess.check_output(
                ["fc-match", "-f", "%{file}\n%{family}", name],
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip().splitlines()
            if len(out) >= 2 and Path(out[0]).is_file():
                base = name.split(":")[0].lower()
                if base in out[1].lower():
                    return out[0]
        except Exception:
            continue
    out = subprocess.check_output(
        ["fc-match", "-f", "%{file}", fallback_pattern],
        text=True,
        stderr=subprocess.DEVNULL,
    ).strip()
    if out and Path(out).is_file():
        return out
    raise RuntimeError(f"Could not resolve font for {candidates}")


class FontBank:
    def __init__(self) -> None:
        self.display_bold = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:style=ExtraBold",
                "JetBrainsMono Nerd Font:style=Bold",
                "Adwaita Mono:weight=bold",
                "DejaVu Sans Mono:style=Bold",
                "Liberation Mono:style=Bold",
            ],
            "monospace:bold",
        )
        self.sub_sans = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:style=SemiBold",
                "JetBrainsMono Nerd Font:style=Medium",
                "Adwaita Sans:weight=medium",
                "Liberation Sans:style=Bold",
            ],
            "sans:bold",
        )
        self.mono_med = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:style=Regular",
                "Adwaita Mono:weight=regular",
                "Liberation Mono",
            ],
            "monospace",
        )
        self.mono_bold = resolve_font_path(
            [
                "JetBrainsMono Nerd Font:style=Bold",
                "Adwaita Mono:weight=bold",
                "Liberation Mono:style=Bold",
            ],
            "monospace:bold",
        )
        self._cache: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}

    def get(self, kind: str, size: int) -> ImageFont.FreeTypeFont:
        key = (kind, size)
        if key not in self._cache:
            self._cache[key] = ImageFont.truetype(getattr(self, kind), size)
        return self._cache[key]


def measure_tracked(font: ImageFont.FreeTypeFont, text: str, tracking: float) -> tuple[float, float]:
    if not text:
        return 0.0, 0.0
    total_w = 0.0
    max_h = 0.0
    for i, ch in enumerate(text):
        bbox = font.getbbox(ch)
        total_w += font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0)
        max_h = max(max_h, bbox[3] - bbox[1])
    return total_w, max_h


def draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    pos: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, ...],
    tracking: float = 0.0,
    align: str = "left",
) -> float:
    total_w, _ = measure_tracked(font, text, tracking)
    x, y = pos
    if align == "center":
        x -= total_w / 2.0
    elif align == "right":
        x -= total_w
    cur_x = x
    for i, ch in enumerate(text):
        draw.text((cur_x, y), ch, font=font, fill=fill)
        cur_x += font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0)
    return total_w


def render_svg_image(svg_markup: str, width: int, height: int) -> Image.Image:
    proc = subprocess.run(
        ["rsvg-convert", "-w", str(width), "-h", str(height)],
        input=svg_markup.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return Image.open(io.BytesIO(proc.stdout)).convert("RGBA")


def six_point_star_points(cx: float, cy: float, r_outer: float, r_inner: float) -> str:
    """Return SVG polygon points for an authentic sharp 6-pointed Chicago municipal star."""
    pts: list[str] = []
    for i in range(12):
        angle = math.radians(-90.0 + i * 30.0)
        rad = r_outer if (i % 2 == 0) else r_inner
        px = cx + rad * math.cos(angle)
        py = cy + rad * math.sin(angle)
        pts.append(f"{px:.2f},{py:.2f}")
    return " ".join(pts)


# ---------------------------------------------------------------------------
# 1. Midnight River (#141924) & Hancock Steel Architectural Canvas
# ---------------------------------------------------------------------------

def make_steel_canvas(seed: int, layout: str, width: int = WIDTH, height: int = HEIGHT) -> Image.Image:
    """Create a Midnight River (#141924) architectural drafting canvas with faint
    structural blueprint grid lines and fine matte dark steel micro-grain.

    Outer 48px perimeter settles cleanly to exact #141924 so multi-monitor edge
    extension (16:9, 21:9, 32:9, portrait) via scripts/adapt-wallpapers.sh is
    100% seamless and borderless.
    """
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:height, 0:width].astype(np.float32)

    edge_x = np.minimum(xx, width - 1 - xx)
    edge_y = np.minimum(yy, height - 1 - yy)
    edge_mask = np.clip((np.minimum(edge_x, edge_y) - 48.0) / 64.0, 0.0, 1.0)

    # Subtle Hancock Steel ambient glow behind artwork / editorial focal zone
    cx = 0.34 if layout == "offset_left" else (0.66 if layout == "offset_right" else 0.50)
    cy = 0.49 if layout != "showcase" else 0.42
    nx = (xx / width) - cx
    ny = (yy / height) - cy
    dist = np.sqrt((nx * 1.05) ** 2 + (ny * 1.2) ** 2)
    steel_lift = (np.clip(1.0 - dist / 0.85, 0.0, 1.0) ** 2.1) * edge_mask

    # Subtle warm river-sunset architectural glow behind editorial crest side
    ecx = 0.78 if layout == "offset_left" else (0.22 if layout == "offset_right" else 0.50)
    ecy = 0.50 if layout != "showcase" else 0.80
    edist = np.sqrt(((xx / width) - ecx) ** 2 + ((yy / height) - ecy) ** 2)
    warm_glow = (np.clip(1.0 - edist / 0.55, 0.0, 1.0) ** 2.6) * edge_mask

    # Faint architectural drafting grid (80px major bay, 20px minor hairline)
    gx_maj = ((xx.astype(np.int32) % 80) == 0).astype(np.float32)
    gy_maj = ((yy.astype(np.int32) % 80) == 0).astype(np.float32)
    major_grid = np.maximum(gx_maj, gy_maj) * edge_mask

    gx_min = ((xx.astype(np.int32) % 20) == 0).astype(np.float32)
    gy_min = ((yy.astype(np.int32) % 20) == 0).astype(np.float32)
    minor_grid = np.maximum(gx_min, gy_min) * (1.0 - major_grid) * edge_mask

    # Matte structural steel micro-grain
    grain = rng.normal(0.0, 1.15, size=(height, width)).astype(np.float32) * edge_mask

    r = MIDNIGHT_RIVER[0] + steel_lift * 8.5 + warm_glow * 5.0 + major_grid * 6.5 + minor_grid * 2.0 + grain
    g = MIDNIGHT_RIVER[1] + steel_lift * 8.0 + warm_glow * 3.0 + major_grid * 7.2 + minor_grid * 2.2 + grain
    b = MIDNIGHT_RIVER[2] + steel_lift * 10.0 + warm_glow * 2.0 + major_grid * 9.0 + minor_grid * 2.8 + grain

    arr = np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255)], axis=-1).astype(np.uint8)
    # Guarantee exact #141924 along outer 48px perimeter
    arr[:48, :, :] = MIDNIGHT_RIVER
    arr[-48:, :, :] = MIDNIGHT_RIVER
    arr[:, :48, :] = MIDNIGHT_RIVER
    arr[:, -48:, :] = MIDNIGHT_RIVER
    return Image.fromarray(arr, mode="RGB").convert("RGBA")


# ---------------------------------------------------------------------------
# 2. Vector Architectural Crest, 4-Star Emblem & Spec Strip
# ---------------------------------------------------------------------------

def build_chicago_crest_svg(size: int = 330) -> str:
    """Architectural Chicago crest: dark Hancock steel octagonal medallion with
    a tapered structural X-brace spire silhouette, twin Municipal Blue (#41829e)
    flag bars, and a crisp 6-pointed River Sunset (#e2714a) Chicago star.
    """
    star_pts = six_point_star_points(160, 152, 42, 16.5)
    mini_stars = []
    for sx in (102, 141, 179, 218):
        mini_stars.append(
            f'<polygon points="{six_point_star_points(sx, 232, 9.5, 3.8)}" fill="{HEX_SUNSET}"/>'
        )
    mini_stars_str = "\n  ".join(mini_stars)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 320 320">
  <!-- Outer chamfered Hancock steel plate -->
  <polygon points="94,18 226,18 302,94 302,226 226,302 94,302 18,226 18,94"
           fill="{HEX_STEEL}" fill-opacity="0.92" stroke="{HEX_IRON}" stroke-width="2.6"/>
  <polygon points="101,28 219,28 292,101 292,219 219,292 101,292 28,219 28,101"
           fill="none" stroke="{HEX_MUTED}" stroke-width="1.0" stroke-opacity="0.45" stroke-dasharray="6 4"/>
  <!-- Cardinal registration ticks -->
  <path d="M 160 6 L 160 24 M 160 296 L 160 314 M 6 160 L 24 160 M 296 160 L 314 160"
        stroke="{HEX_SUNSET}" stroke-width="2.2" stroke-linecap="square"/>
  <!-- Subtle outer steel ring & architectural truss diamond -->
  <circle cx="160" cy="152" r="96" fill="none" stroke="{HEX_IRON}" stroke-width="2.4"/>
  <circle cx="160" cy="152" r="84" fill="none" stroke="{HEX_BLUE}" stroke-width="1.2" stroke-opacity="0.72"/>
  <!-- Subtle Hancock X-braced framing behind central star (inside crest only) -->
  <g stroke="{HEX_IRON}" stroke-width="2.2" stroke-opacity="0.78">
    <line x1="112" y1="84" x2="208" y2="216"/>
    <line x1="208" y1="84" x2="112" y2="216"/>
    <line x1="102" y1="84" x2="218" y2="84"/>
    <line x1="102" y1="216" x2="218" y2="216"/>
  </g>
  <!-- Twin Municipal Blue flag bars -->
  <rect x="78" y="106" width="164" height="7" fill="{HEX_BLUE}" fill-opacity="0.92"/>
  <rect x="78" y="191" width="164" height="7" fill="{HEX_BLUE}" fill-opacity="0.92"/>
  <!-- Central 6-pointed Chicago Municipal Star -->
  <polygon points="{star_pts}" fill="{HEX_SUNSET}" stroke="{HEX_BRIGHT}" stroke-width="1.6" stroke-linejoin="miter"/>
  <circle cx="160" cy="152" r="7.5" fill="{HEX_BG}" stroke="{HEX_BRASS}" stroke-width="1.6"/>
  <!-- 4-star municipal row -->
  {mini_stars_str}
  <!-- Micro architectural coordinates -->
  <text x="160" y="48" text-anchor="middle" font-family="monospace" font-size="9.5" font-weight="bold" letter-spacing="2.4" fill="{HEX_FG}">CHICAGO // 1837</text>
  <text x="160" y="278" text-anchor="middle" font-family="monospace" font-size="9.2" font-weight="bold" letter-spacing="2.2" fill="{HEX_MUTED}">STEEL &amp; LIMESTONE</text>
</svg>"""


def build_four_star_strip_svg(width: int = 340, height: int = 44) -> str:
    """Compact Chicago flag motif strip: twin Municipal Blue bars + four 6-pointed terracotta stars."""
    stars = "\n  ".join(
        f'<polygon points="{six_point_star_points(sx, 22, 11.5, 4.5)}" fill="{HEX_SUNSET}" stroke="{HEX_BRIGHT}" stroke-width="0.7"/>'
        for sx in (88, 142, 198, 252)
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 340 44">
  <rect x="8" y="2" width="324" height="4" fill="{HEX_BLUE}"/>
  <rect x="8" y="38" width="324" height="4" fill="{HEX_BLUE}"/>
  <line x1="8" y1="22" x2="62" y2="22" stroke="{HEX_IRON}" stroke-width="1.4"/>
  <line x1="278" y1="22" x2="332" y2="22" stroke="{HEX_IRON}" stroke-width="1.4"/>
  {stars}
</svg>"""


def build_spec_bar_svg(sector_code: str, plate_num: int, width: int = 720, height: int = 84) -> str:
    """Architectural blueprint specification strip for offset & showcase plates."""
    serial = f"PL-{plate_num:02d} // 2880x1800"
    mini_star = six_point_star_points(46, 43, 15, 6.0)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 720 84">
  <rect x="2" y="2" width="716" height="80" fill="{HEX_STEEL}" fill-opacity="0.92" stroke="{HEX_IRON}" stroke-width="1.8"/>
  <rect x="7" y="7" width="706" height="70" fill="none" stroke="{HEX_BEAM}" stroke-width="1.0"/>
  <!-- Corner accent brackets -->
  <path d="M 2 18 L 2 2 L 18 2 M 702 2 L 718 2 L 718 18 M 2 66 L 2 82 L 18 82 M 702 82 L 718 82 L 718 66"
        fill="none" stroke="{HEX_SUNSET}" stroke-width="2.2"/>
  <!-- Left 6-pointed star emblem -->
  <polygon points="{mini_star}" fill="{HEX_SUNSET}" stroke="{HEX_BRIGHT}" stroke-width="0.9"/>
  <rect x="76" y="18" width="3" height="48" fill="{HEX_BLUE}"/>
  <!-- Center architectural elevation scale -->
  <line x1="98" y1="45" x2="454" y2="45" stroke="{HEX_IRON}" stroke-width="1.3"/>
  <g stroke="{HEX_MUTED}" stroke-width="1.2">
    <line x1="118" y1="38" x2="118" y2="52"/>
    <line x1="162" y1="41" x2="162" y2="49"/>
    <line x1="206" y1="38" x2="206" y2="52"/>
    <line x1="250" y1="41" x2="250" y2="49"/>
    <line x1="294" y1="35" x2="294" y2="55"/>
    <line x1="338" y1="41" x2="338" y2="49"/>
    <line x1="382" y1="38" x2="382" y2="52"/>
    <line x1="426" y1="41" x2="426" y2="49"/>
  </g>
  <polygon points="294,27 300,34 288,34" fill="{HEX_BRASS}"/>
  <text x="98" y="24" font-family="monospace" font-size="11.2" font-weight="bold" letter-spacing="2.0" fill="{HEX_FG}">STEEL // #1C1E24 • STONE // #D8D9D4</text>
  <text x="98" y="70" font-family="monospace" font-size="10.8" letter-spacing="1.8" fill="{HEX_MUTED}">RIVER // #141924 • SUNSET // #E2714A</text>
  <!-- Vertical divider -->
  <line x1="476" y1="16" x2="476" y2="68" stroke="{HEX_IRON}" stroke-width="1.2" stroke-dasharray="3 3"/>
  <!-- Right telemetry block -->
  <text x="496" y="36" font-family="monospace" font-size="14" font-weight="bold" letter-spacing="1.8" fill="{HEX_BRIGHT}">{sector_code}</text>
  <text x="496" y="60" font-family="monospace" font-size="12" letter-spacing="1.5" fill="{HEX_MUTED}">{serial}</text>
  <!-- Palette swatch pips -->
  <rect x="684" y="19" width="10" height="10" fill="{HEX_SUNSET}"/>
  <rect x="684" y="37" width="10" height="10" fill="{HEX_BRASS}"/>
  <rect x="684" y="55" width="10" height="10" fill="{HEX_BLUE}"/>
</svg>"""


# ---------------------------------------------------------------------------
# 3. Hancock Structural Steel Outer Rail Frame (STRICTLY ON OUTER BORDER/RAILS)
# ---------------------------------------------------------------------------

def draw_hancock_outer_rails(canvas: Image.Image, fonts: FontBank, plate: PlateSpec) -> None:
    """Draw subtle Hancock-style X-braced dark steel structural rails strictly
    around the outer border perimeter (outside x=84..2796, y=84..1716), keeping
    the outer 48px margin exact #141924 and NEVER crossing over any photograph.
    """
    draw = ImageDraw.Draw(canvas)
    m_out = 54   # >= 48px guarantees outer 48px perimeter stays 100% pure #141924!
    rail = 24    # 24px structural steel box rail strictly along outer perimeter
    x0, y0, x1, y1 = m_out, m_out, WIDTH - m_out, HEIGHT - m_out
    ix0, iy0, ix1, iy1 = x0 + rail, y0 + rail, x1 - rail, y1 - rail

    # Dark Hancock Steel rail background strips (4 perimeter rails only)
    draw.rectangle([x0, y0, x1, iy0], fill=(*HANCOCK_STEEL, 245))
    draw.rectangle([x0, iy1, x1, y1], fill=(*HANCOCK_STEEL, 245))
    draw.rectangle([x0, iy0, ix0, iy1], fill=(*HANCOCK_STEEL, 245))
    draw.rectangle([ix1, iy0, x1, iy1], fill=(*HANCOCK_STEEL, 245))

    # Subtle Hancock X-braced diagonal structural bays STRICTLY inside left & right outer vertical rails
    bay_h = 128
    y_cur = iy0
    while y_cur < iy1:
        y_next = min(y_cur + bay_h, iy1)
        # Left vertical steel truss bay
        draw.line([(x0 + 3, y_cur), (ix0 - 3, y_next)], fill=(*DARK_IRON, 175), width=2)
        draw.line([(ix0 - 3, y_cur), (x0 + 3, y_next)], fill=(*DARK_IRON, 175), width=2)
        draw.line([(x0, y_cur), (ix0, y_cur)], fill=(*RIVETED_BEAM, 230), width=2)
        # Right vertical steel truss bay
        draw.line([(ix1 + 3, y_cur), (x1 - 3, y_next)], fill=(*DARK_IRON, 175), width=2)
        draw.line([(x1 - 3, y_cur), (ix1 + 3, y_next)], fill=(*DARK_IRON, 175), width=2)
        draw.line([(ix1, y_cur), (x1, y_cur)], fill=(*RIVETED_BEAM, 230), width=2)
        # Subtle gusset rivet pips at intersections
        mid_y = (y_cur + y_next) // 2
        draw.rectangle([x0 + rail // 2 - 1, mid_y - 1, x0 + rail // 2 + 1, mid_y + 1], fill=(*LIMESTONE_GREY, 90))
        draw.rectangle([ix1 + rail // 2 - 1, mid_y - 1, ix1 + rail // 2 + 1, mid_y + 1], fill=(*LIMESTONE_GREY, 90))
        y_cur = y_next

    # Subtle Hancock X-braced horizontal bays STRICTLY inside top & bottom outer rails
    bay_w = 160
    x_cur = ix0
    while x_cur < ix1:
        x_next = min(x_cur + bay_w, ix1)
        # Top horizontal rail bay
        draw.line([(x_cur, y0 + 3), (x_next, iy0 - 3)], fill=(*DARK_IRON, 155), width=2)
        draw.line([(x_next, y0 + 3), (x_cur, iy0 - 3)], fill=(*DARK_IRON, 155), width=2)
        draw.line([(x_cur, y0), (x_cur, iy0)], fill=(*RIVETED_BEAM, 220), width=2)
        # Bottom horizontal rail bay
        draw.line([(x_cur, iy1 + 3), (x_next, y1 - 3)], fill=(*DARK_IRON, 155), width=2)
        draw.line([(x_next, iy1 + 3), (x_cur, y1 - 3)], fill=(*DARK_IRON, 155), width=2)
        draw.line([(x_cur, iy1), (x_cur, y1)], fill=(*RIVETED_BEAM, 220), width=2)
        x_cur = x_next

    # Crisp outer and inner steel flange borders
    draw.rectangle([x0, y0, x1, y1], outline=(*DARK_IRON, 240), width=2)
    draw.rectangle([ix0, iy0, ix1, iy1], outline=(*DARK_IRON, 215), width=2)

    # Corner structural gusset plates with River Sunset terracotta & Municipal Blue registration pips
    for gx0, gy0 in [(x0, y0), (ix1, y0), (x0, iy1), (ix1, iy1)]:
        draw.rectangle([gx0, gy0, gx0 + rail, gy0 + rail], fill=(*RIVETED_BEAM, 255), outline=(*DARK_IRON, 255), width=2)
        cx, cy = gx0 + rail // 2, gy0 + rail // 2
        draw.rectangle([cx - 3, cy - 3, cx + 3, cy + 3], fill=(*RIVER_SUNSET, 245))

    # Top-left micro architectural spec tag & bottom-right colophon (inside inner rail)
    f_micro = fonts.get("mono_med", 18)
    f_colophon = fonts.get("mono_med", 19)
    draw_tracked_text(
        draw,
        (ix0 + 26, iy0 + 18),
        f"CHICAGO // ARCHITECTURAL STEEL & STONE // PLATE {plate.plate_num:02d}",
        f_micro,
        (*LIMESTONE_GREY, 220),
        tracking=2.4,
        align="left",
    )
    draw_tracked_text(
        draw,
        (ix1 - 26, iy0 + 18),
        COORDS_TEXT,
        f_micro,
        (*WEATHERED_MORTAR, 215),
        tracking=2.2,
        align="right",
    )
    draw_tracked_text(
        draw,
        (ix1 - 26, iy1 - 38),
        BUILT_BY_TEXT,
        f_colophon,
        (*LIMESTONE_GREY, 215),
        tracking=2.6,
        align="right",
    )


# ---------------------------------------------------------------------------
# 4. Artwork Preparation & Unobstructed Steel/Stone Frame
# ---------------------------------------------------------------------------

def prepare_artwork(src_path: Path, max_w: int, max_h: int) -> tuple[Image.Image, float, float]:
    """Load source photograph and scale strictly preserving native aspect ratio.
    Zero stretching, zero squishing, zero cropping.
    """
    with Image.open(src_path) as raw:
        rgb = raw.convert("RGB")
        src_w, src_h = rgb.size

    native_ar = src_w / src_h
    scale = min(max_w / src_w, max_h / src_h)
    new_w = max(1, int(round(src_w * scale)))
    new_h = max(1, int(round(src_h * scale)))
    resized = rgb.resize((new_w, new_h), Image.Resampling.LANCZOS)
    rendered_ar = new_w / new_h
    return resized, native_ar, rendered_ar


def paste_framed_artwork(
    canvas: Image.Image,
    art: Image.Image,
    cx: int,
    cy: int,
) -> tuple[int, int, int, int]:
    """Composite photograph inside a clean, unobstructed Hancock Steel & Dark Iron
    double-hairline frame with exterior architectural corner brackets.
    Zero bars, zero X-bracing, zero watermarks cross over the photograph.
    """
    aw, ah = art.size
    ax = int(round(cx - aw / 2))
    ay = int(round(cy - ah / 2))

    mat_pad = 12
    fx0, fy0 = ax - mat_pad - 10, ay - mat_pad - 10
    fx1, fy1 = ax + aw + mat_pad + 10, ay + ah + mat_pad + 10

    # Deep architectural contact shadow under the recessed frame
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(shadow)
    sdraw.rectangle([fx0 + 8, fy0 + 12, fx1 + 12, fy1 + 16], fill=(5, 7, 12, 130))
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=18))
    canvas.alpha_composite(shadow)

    draw = ImageDraw.Draw(canvas)
    # Recessed Hancock Steel mat card behind frame
    draw.rectangle([fx0, fy0, fx1, fy1], fill=(*HANCOCK_STEEL, 255))
    # Crisp Midnight River inner aperture bevel directly around photo
    draw.rectangle([ax - 3, ay - 3, ax + aw + 2, ay + ah + 2], fill=(*MIDNIGHT_RIVER, 255))

    # Paste zero-distortion, 100% unobstructed photograph
    canvas.paste(art.convert("RGBA"), (ax, ay))

    # Double hairline borders strictly outside the photo aperture
    draw.rectangle([fx0, fy0, fx1, fy1], outline=(*DARK_IRON, 245), width=2)
    draw.rectangle([fx0 + 7, fy0 + 7, fx1 - 7, fy1 - 7], outline=(*RIVETED_BEAM, 235), width=1)

    # Exterior architectural L-brackets + terracotta registration pips (outside frame)
    gap = 12
    bl = 34
    bx0, by0, bx1, by1 = fx0 - gap, fy0 - gap, fx1 + gap, fy1 + gap
    b_col = (*LIMESTONE_GREY, 220)
    draw.line([(bx0, by0 + bl), (bx0, by0), (bx0 + bl, by0)], fill=b_col, width=2)
    draw.line([(bx1 - bl, by0), (bx1, by0), (bx1, by0 + bl)], fill=b_col, width=2)
    draw.line([(bx0, by1 - bl), (bx0, by1), (bx0 + bl, by1)], fill=b_col, width=2)
    draw.line([(bx1 - bl, by1), (bx1, by1), (bx1, by1 - bl)], fill=b_col, width=2)

    pip = 5
    for px, py in [(bx0, by0), (bx1 - pip, by0), (bx0, by1 - pip), (bx1 - pip, by1 - pip)]:
        draw.rectangle([px, py, px + pip, py + pip], fill=(*RIVER_SUNSET, 245))

    return (fx0, fy0, fx1, fy1)


# ---------------------------------------------------------------------------
# 5. Plate Renderers (Offset Left/Right & Centered Showcase)
# ---------------------------------------------------------------------------

def render_plate(
    plate: PlateSpec,
    src_path: Path,
    fonts: FontBank,
    crest_lg: Image.Image,
    star_strip: Image.Image,
) -> tuple[Image.Image, float, float]:
    canvas = make_steel_canvas(seed=31200 + plate.plate_num, layout=plate.layout)
    draw_hancock_outer_rails(canvas, fonts, plate)
    draw = ImageDraw.Draw(canvas)

    if plate.layout in ("offset_left", "offset_right"):
        # Generous architectural aperture supporting both landscape & tall portrait skyscrapers
        max_w, max_h = 1520, 1300
        art, native_ar, rendered_ar = prepare_artwork(src_path, max_w, max_h)

        if plate.layout == "offset_left":
            art_cx = 930
            col_cx = 2240
        else:
            art_cx = WIDTH - 930
            col_cx = WIDTH - 2240

        art_cy = HEIGHT // 2 + 8
        paste_framed_artwork(canvas, art, art_cx, art_cy)

        # Editorial Typography & Municipal Crest Column
        cw, ch = crest_lg.size
        crest_y = 330
        canvas.alpha_composite(crest_lg, (int(col_cx - cw // 2), crest_y))

        f_title = fonts.get("display_bold", 112)
        f_sub = fonts.get("sub_sans", 24)
        f_stage = fonts.get("mono_bold", 22)

        t_y = crest_y + ch + 52
        draw_tracked_text(draw, (col_cx, t_y), TITLE_MAIN, f_title, (*DAYLIGHT_STONE, 255), tracking=16.0, align="center")

        sub_y = t_y + 132
        draw_tracked_text(draw, (col_cx, sub_y), SUBTITLE_TEXT, f_sub, (*LIMESTONE_GREY, 255), tracking=5.0, align="center")

        # 4-Star Municipal Flag Motif Strip
        sw, sh = star_strip.size
        strip_y = sub_y + 52
        canvas.alpha_composite(star_strip, (int(col_cx - sw // 2), strip_y))

        # Architectural plate label
        stage_y = strip_y + sh + 34
        draw_tracked_text(
            draw,
            (col_cx, stage_y),
            f"PLATE {plate.plate_num:02d} // {plate.stage_label}",
            f_stage,
            (*LIMESTONE_LIGHT, 245),
            tracking=3.6,
            align="center",
        )

        # Blueprint specification bar
        tbar = render_svg_image(build_spec_bar_svg(plate.sector_code, plate.plate_num, 700, 82), 700, 82)
        canvas.alpha_composite(tbar, (int(col_cx - tbar.width // 2), stage_y + 68))

    else:
        # Full-Width Centered Showcase Hero Layout
        max_w, max_h = 1940, 1080
        art, native_ar, rendered_ar = prepare_artwork(src_path, max_w, max_h)
        paste_framed_artwork(canvas, art, WIDTH // 2, 705)

        f_title = fonts.get("display_bold", 78)
        f_sub = fonts.get("sub_sans", 22)
        f_stage = fonts.get("mono_bold", 20)

        # Compact 4-star Chicago municipal strip above centered title
        sw, sh = star_strip.size
        strip_y = 1326
        canvas.alpha_composite(star_strip, (WIDTH // 2 - sw // 2, strip_y))

        ty = strip_y + sh + 20
        draw_tracked_text(draw, (WIDTH // 2, ty), TITLE_MAIN, f_title, (*DAYLIGHT_STONE, 255), tracking=18.0, align="center")

        sub_y = ty + 92
        draw_tracked_text(draw, (WIDTH // 2, sub_y), SUBTITLE_TEXT, f_sub, (*LIMESTONE_GREY, 255), tracking=5.5, align="center")

        div_y = sub_y + 42
        draw.line([(WIDTH // 2 - 340, div_y), (WIDTH // 2 - 18, div_y)], fill=(*DARK_IRON, 230), width=2)
        draw.line([(WIDTH // 2 + 18, div_y), (WIDTH // 2 + 340, div_y)], fill=(*DARK_IRON, 230), width=2)
        draw.polygon(
            [(WIDTH // 2, div_y - 7), (WIDTH // 2 + 7, div_y), (WIDTH // 2, div_y + 7), (WIDTH // 2 - 7, div_y)],
            fill=(*RIVER_SUNSET, 255),
        )

        draw_tracked_text(
            draw,
            (WIDTH // 2, div_y + 22),
            f"PLATE {plate.plate_num:02d} // {plate.stage_label} • SHOWCASE",
            f_stage,
            (*LIMESTONE_LIGHT, 240),
            tracking=3.8,
            align="center",
        )

        # Compact spec strip bottom-left inside inner rail
        tbar = render_svg_image(build_spec_bar_svg(plate.sector_code, plate.plate_num, 520, 60), 520, 60)
        canvas.alpha_composite(tbar, (108, HEIGHT - 164))

    return canvas.convert("RGB"), native_ar, rendered_ar


# ---------------------------------------------------------------------------
# 6. README Hero Banner (1600x900 Architectural Steel & Stone)
# ---------------------------------------------------------------------------

def render_hero_banner(left_art_path: Path, right_art_path: Path, fonts: FontBank, out_path: Path) -> None:
    bw, bh = 1600, 900
    canvas = make_steel_canvas(seed=31299, layout="showcase", width=bw, height=bh)
    draw = ImageDraw.Draw(canvas)

    # Subtle outer Hancock steel perimeter rails on banner
    m, rail = 20, 14
    x0, y0, x1, y1 = m, m, bw - m, bh - m
    ix0, iy0, ix1, iy1 = x0 + rail, y0 + rail, x1 - rail, y1 - rail
    draw.rectangle([x0, y0, x1, iy0], fill=(*HANCOCK_STEEL, 245))
    draw.rectangle([x0, iy1, x1, y1], fill=(*HANCOCK_STEEL, 245))
    draw.rectangle([x0, iy0, ix0, iy1], fill=(*HANCOCK_STEEL, 245))
    draw.rectangle([ix1, iy0, x1, iy1], fill=(*HANCOCK_STEEL, 245))

    for y_cur in range(iy0, iy1, 82):
        y_next = min(y_cur + 82, iy1)
        draw.line([(x0 + 2, y_cur), (ix0 - 2, y_next)], fill=(*DARK_IRON, 180), width=1)
        draw.line([(ix0 - 2, y_cur), (x0 + 2, y_next)], fill=(*DARK_IRON, 180), width=1)
        draw.line([(ix1 + 2, y_cur), (x1 - 2, y_next)], fill=(*DARK_IRON, 180), width=1)
        draw.line([(x1 - 2, y_cur), (ix1 + 2, y_next)], fill=(*DARK_IRON, 180), width=1)
    draw.rectangle([x0, y0, x1, y1], outline=(*DARK_IRON, 240), width=2)
    draw.rectangle([ix0, iy0, ix1, iy1], outline=(*DARK_IRON, 210), width=1)
    for gx0, gy0 in [(x0, y0), (ix1, y0), (x0, iy1), (ix1, iy1)]:
        draw.rectangle([gx0, gy0, gx0 + rail, gy0 + rail], fill=(*RIVETED_BEAM, 255), outline=(*DARK_IRON, 255), width=1)
        draw.rectangle([gx0 + rail // 2 - 2, gy0 + rail // 2 - 2, gx0 + rail // 2 + 2, gy0 + rail // 2 + 2], fill=(*RIVER_SUNSET, 245))

    def fit_panel(p: Path, pw: int, ph: int) -> Image.Image:
        with Image.open(p) as raw:
            im = raw.convert("RGB")
            iw, ih = im.size
            scale = max(pw / iw, ph / ih)
            nw, nh = int(round(iw * scale)), int(round(ih * scale))
            im = im.resize((nw, nh), Image.Resampling.LANCZOS)
            lx = (nw - pw) // 2
            ly = (nh - ph) // 2
            return im.crop((lx, ly, lx + pw, ly + ph))

    pw, ph = 390, 620
    py = (bh - ph) // 2
    for px, pth in [(78, left_art_path), (bw - 78 - pw, right_art_path)]:
        panel = fit_panel(pth, pw, ph)
        draw.rectangle([px - 10, py - 10, px + pw + 10, py + ph + 10], fill=(*HANCOCK_STEEL, 255), outline=(*DARK_IRON, 245), width=2)
        draw.rectangle([px - 2, py - 2, px + pw + 1, py + ph + 1], fill=(*MIDNIGHT_RIVER, 255))
        canvas.paste(panel.convert("RGBA"), (px, py))

    ccx = bw // 2
    crest = render_svg_image(build_chicago_crest_svg(228), 228, 228)
    canvas.alpha_composite(crest, (ccx - 114, 110))

    f_title = fonts.get("display_bold", 78)
    f_sub = fonts.get("sub_sans", 18)
    f_meta = fonts.get("mono_bold", 15)

    draw_tracked_text(draw, (ccx, 376), TITLE_MAIN, f_title, (*DAYLIGHT_STONE, 255), tracking=12.0, align="center")
    draw_tracked_text(draw, (ccx, 474), SUBTITLE_TEXT, f_sub, (*LIMESTONE_GREY, 255), tracking=3.8, align="center")

    strip = render_svg_image(build_four_star_strip_svg(280, 36), 280, 36)
    canvas.alpha_composite(strip, (ccx - 140, 524))

    draw_tracked_text(
        draw,
        (ccx, 588),
        "OMARCHY 4.6+ THEME // HANCOCK STEEL & LIMESTONE",
        f_meta,
        (*LIMESTONE_LIGHT, 240),
        tracking=2.0,
        align="center",
    )

    tbar = render_svg_image(build_spec_bar_svg("CHI // 4.6+", 28, 470, 56), 470, 56)
    canvas.alpha_composite(tbar, (ccx - 235, 650))

    draw_tracked_text(
        draw,
        (ix1 - 18, iy1 - 28),
        BUILT_BY_TEXT,
        fonts.get("mono_med", 15),
        (*LIMESTONE_GREY, 225),
        tracking=2.0,
        align="right",
    )

    canvas.convert("RGB").save(out_path, format="JPEG", quality=92, optimize=True)


def save_clean_webp(img: Image.Image, out_path: Path, quality: int = WEBP_QUALITY) -> None:
    """Save crisp WebP with stripped EXIF/ICC metadata."""
    img.save(out_path, format="WEBP", quality=quality, method=6)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Chicago Architectural Steel & Stone wallpapers.")
    parser.add_argument("--source-dir", type=Path, required=True, help="Directory of source Chicago photographs")
    parser.add_argument("--output-dir", type=Path, required=True, help="Output directory for 2880x1800 WebP wallpapers")
    parser.add_argument("--assets-dir", type=Path, default=None, help="Optional assets directory for README previews & hero banner")
    parser.add_argument("--workers", type=int, default=4, help="Parallel worker count")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    if args.assets_dir:
        args.assets_dir.mkdir(parents=True, exist_ok=True)

    fonts = FontBank()
    crest_lg = render_svg_image(build_chicago_crest_svg(330), 330, 330)
    star_strip = render_svg_image(build_four_star_strip_svg(360, 46), 360, 46)

    preview_map = {
        1: "preview-offset-01.webp",
        2: "preview-offset-02.webp",
        13: "preview-offset-13.webp",
        24: "preview-showcase-24.webp",
    }

    def process_one(plate: PlateSpec) -> str:
        src_path = args.source_dir / plate.filename
        if not src_path.is_file():
            raise FileNotFoundError(f"Source wallpaper not found: {src_path}")
        out_name = f"chi_{plate.plate_num:02d}_{plate.slug}.webp"
        out_path = args.output_dir / out_name
        img, native_ar, rendered_ar = render_plate(plate, src_path, fonts, crest_lg, star_strip)
        save_clean_webp(img, out_path, WEBP_QUALITY)

        if args.assets_dir and plate.plate_num in preview_map:
            thumb = img.resize((1200, 750), Image.Resampling.LANCZOS)
            save_clean_webp(thumb, args.assets_dir / preview_map[plate.plate_num], 80)

        ar_delta = abs(native_ar - rendered_ar)
        return f"OK {out_name} ({out_path.stat().st_size // 1024} KB, ar_delta={ar_delta:.5f})"

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for msg in pool.map(process_one, PLATES):
            print(msg, flush=True)

    if args.assets_dir:
        render_hero_banner(
            args.source_dir / "1600x900.jpg",
            args.source_dir / "max-bender-s4I1xpX_ny8-unsplash.jpg",
            fonts,
            args.assets_dir / "chicago-banner.jpg",
        )
        print(f"OK chicago-banner.jpg -> {args.assets_dir / 'chicago-banner.jpg'}", flush=True)

    print(f"Generated {len(PLATES)} wallpapers in {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
