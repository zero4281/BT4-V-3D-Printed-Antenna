#!/usr/bin/env python3
"""
BT4-V 3D Printed Antenna — 2D Technical Drawing Generator (v0.4.0)

Generates the master engineering 2D technical drawing deliverable:
    'BT4-V 2D Drawing.png' (2200 × 1500 px) in the project root directory.

Technical Specifications & Requirements Baseline:
- Requirements Baseline: Requirements.md §3, §4, §12.1, §14, §15, §16.3 (v0.4.0)
- Deliverable: Exactly 2200 x 1500 px PNG image, >10 kB file size.
- Theme: High-contrast blueprint/engineering theme (#0B1D3A dark blue canvas,
  crisp white and cyan line art, 3.0 mm THHN / 2.05 mm bare-copper element
  callouts, 700 × 500 mm top-pane window envelope, dimension lines, and
  formal ASME/ISO style title block).

Usage:
    python3 python/bt4v_drawing.py [-h | --help] [output_path]
"""

import math
import os
import sys
from PIL import Image, ImageDraw, ImageFont

# -----------------------------------------------------------------------------
# DIRECTORY SELF-RESOLUTION & CONSTANTS
# -----------------------------------------------------------------------------
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
OUTPUT_FILENAME = "BT4-V 2D Drawing.png"
OUTPUT_PATH = os.path.join(PROJECT_ROOT, OUTPUT_FILENAME)

CANVAS_WIDTH = 2200
CANVAS_HEIGHT = 1500
MIN_FILE_SIZE_BYTES = 10 * 1024  # >10 kB per Testing Strategy §2.2

# -----------------------------------------------------------------------------
# COLOR PALETTE (High-Contrast Engineering Blueprint Theme)
# -----------------------------------------------------------------------------
COLOR_BG = (11, 29, 58)             # Deep blueprint dark blue #0B1D3A
COLOR_GRID_MINOR = (17, 40, 75)     # Blueprint fine grid
COLOR_GRID_MAJOR = (24, 52, 94)     # Blueprint major grid
COLOR_FRAME_OUTER = (59, 117, 196)  # Outer border #3B75C4
COLOR_FRAME_INNER = (31, 74, 128)   # Inner border
COLOR_PANEL_BG = (13, 34, 66)       # Subtle panel background
COLOR_PANEL_BORDER = (38, 86, 150)  # Panel bounding box
COLOR_HEADER_BG = (20, 52, 98)      # Panel header fill
COLOR_ROW_ALT = (16, 42, 80)        # Alternating table row fill

# Functional & Schematic Elements
COLOR_PLASTIC_FILL = (24, 60, 110)      # 3D printed components fill
COLOR_PLASTIC_OUTLINE = (92, 168, 255)  # 3D printed components stroke #5CA8FF
COLOR_PLASTIC_DETAIL = (48, 106, 184)   # Internal ribs / tenons / saddles
COLOR_THHN_JACKET = (218, 122, 38)      # 3.0 mm OD 12 AWG THHN insulated wire
COLOR_COPPER = (255, 175, 85)           # Stripped 2.05 mm bare copper windows
COLOR_COPPER_REAR = (170, 95, 34)       # Transposed THHN phase line (rear)
COLOR_HARDWARE = (225, 232, 245)        # M4 & M3 screws, washers, captive nuts
COLOR_BALUN_BODY = (30, 48, 72)         # Free-hanging RCA VH101R cone casing
COLOR_BALUN_ACCENT = (165, 185, 200)    # RCA balun label/F-connector hardware
COLOR_COAX = (33, 43, 54)               # RG6 coax jacket
COLOR_COAX_HL = (105, 128, 150)         # RG6 coax highlight
COLOR_EYELET_RING = (120, 180, 255)     # Suspension cord / eyelets
COLOR_WINDOW_ENV = (76, 175, 145)       # 700 x 500 mm top window pane envelope
COLOR_SASH_LOCK = (235, 135, 85)        # 500 mm mid-window sash lock boundary

# Annotation & Typography
COLOR_DIM_LINE = (79, 195, 247)         # Dimension lines & leader arrows #4FC3F7
COLOR_DIM_TEXT = (225, 245, 254)        # Dimension text pill fill / text
COLOR_CENTERLINE = (74, 144, 226)       # Centerline axis #4A90E2
COLOR_PROJECTION = (100, 160, 235)      # Orthographic projection lines
COLOR_TEXT_WHITE = (255, 255, 255)      # Primary titles and headings
COLOR_TEXT_CYAN = (129, 212, 250)       # Subheadings & emphasis #81D4FA
COLOR_TEXT_GOLD = (255, 183, 77)        # Electrical & callout highlights #FFB74D
COLOR_TEXT_GREEN = (129, 199, 132)      # Approved / pass status badges
COLOR_TEXT_MUTED = (165, 190, 220)      # Body descriptions & secondary specs


# -----------------------------------------------------------------------------
# FONT LOADER WITH COMPREHENSIVE FALLBACKS
# -----------------------------------------------------------------------------
def load_font(size: int, bold: bool = False, mono: bool = False) -> ImageFont.ImageFont:
    """Loads best available TrueType font on Linux/Unix systems with graceful fallback."""
    if mono:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
            "/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf" if bold else
            "/usr/share/fonts/truetype/freefont/FreeMono.ttf",
            "/usr/share/fonts/truetype/ubuntu/UbuntuMono[wght].ttf",
        ]
    else:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf" if bold else
            "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
            "/usr/share/fonts/truetype/ubuntu/UbuntuSans[wdth,wght].ttf",
        ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


# Font instances
FONT_MAIN_TITLE = load_font(23, bold=True)
FONT_MAIN_SUB = load_font(12, bold=False)
FONT_PANEL_HDR = load_font(14, bold=True)
FONT_SUBHDR = load_font(12, bold=True)
FONT_REGULAR = load_font(11, bold=False)
FONT_BOLD = load_font(11, bold=True)
FONT_SMALL = load_font(9, bold=False)
FONT_SMALL_BOLD = load_font(9, bold=True)
FONT_TINY = load_font(8, bold=False)
FONT_TINY_BOLD = load_font(8, bold=True)
FONT_MONO = load_font(10, bold=False, mono=True)
FONT_MONO_BOLD = load_font(10, bold=True, mono=True)


# -----------------------------------------------------------------------------
# GRAPHICS PRIMITIVES & ANNOTATION UTILITIES
# -----------------------------------------------------------------------------
def draw_arrowhead(draw: ImageDraw.ImageDraw, x: float, y: float, angle_rad: float,
                   size: float = 7.0, color: tuple = COLOR_DIM_LINE):
    """Draws a solid filled engineering arrowhead pointing in angle_rad direction."""
    tip = (x, y)
    spread = 0.42  # radians (~24 degrees)
    left = (
        x - size * math.cos(angle_rad - spread),
        y - size * math.sin(angle_rad - spread)
    )
    right = (
        x - size * math.cos(angle_rad + spread),
        y - size * math.sin(angle_rad + spread)
    )
    draw.polygon([tip, left, right], fill=color)


def draw_dashed_line(draw: ImageDraw.ImageDraw, x1: float, y1: float, x2: float, y2: float,
                     color: tuple, dash: float = 6.0, gap: float = 4.0, width: int = 1):
    """Draws a dashed line from (x1, y1) to (x2, y2)."""
    dx = x2 - x1
    dy = y2 - y1
    dist = math.hypot(dx, dy)
    if dist < 1e-4:
        return
    ux = dx / dist
    uy = dy / dist
    traveled = 0.0
    drawing = True
    while traveled < dist:
        seg = min(dash if drawing else gap, dist - traveled)
        nx = x1 + (traveled + seg) * ux
        ny = y1 + (traveled + seg) * uy
        if drawing:
            draw.line([(x1 + traveled * ux, y1 + traveled * uy), (nx, ny)], fill=color, width=width)
        traveled += seg
        drawing = not drawing


def draw_dashed_rect(draw: ImageDraw.ImageDraw, x1: float, y1: float, x2: float, y2: float,
                     color: tuple, dash: float = 8.0, gap: float = 5.0, width: int = 1):
    """Draws a dashed rectangle outline."""
    draw_dashed_line(draw, x1, y1, x2, y1, color=color, dash=dash, gap=gap, width=width)
    draw_dashed_line(draw, x2, y1, x2, y2, color=color, dash=dash, gap=gap, width=width)
    draw_dashed_line(draw, x2, y2, x1, y2, color=color, dash=dash, gap=gap, width=width)
    draw_dashed_line(draw, x1, y2, x1, y1, color=color, dash=dash, gap=gap, width=width)


def draw_centerline(draw: ImageDraw.ImageDraw, x1: float, y1: float, x2: float, y2: float,
                    color: tuple = COLOR_CENTERLINE, width: int = 1):
    """Draws an ASME standard centerline (long-dash, short-dash, long-dash)."""
    dx = x2 - x1
    dy = y2 - y1
    dist = math.hypot(dx, dy)
    if dist < 1e-4:
        return
    ux = dx / dist
    uy = dy / dist
    pattern = [(16.0, True), (5.0, False), (4.0, True), (5.0, False)]
    pat_idx = 0
    traveled = 0.0
    while traveled < dist:
        seg_len, is_line = pattern[pat_idx]
        actual_seg = min(seg_len, dist - traveled)
        if is_line:
            draw.line([
                (x1 + traveled * ux, y1 + traveled * uy),
                (x1 + (traveled + actual_seg) * ux, y1 + (traveled + actual_seg) * uy)
            ], fill=color, width=width)
        traveled += actual_seg
        pat_idx = (pat_idx + 1) % len(pattern)


def draw_dim_h(draw: ImageDraw.ImageDraw, x1: float, x2: float, y: float, text: str,
               ext_y1: float = None, ext_y2: float = None, font: ImageFont.ImageFont = FONT_BOLD,
               color: tuple = COLOR_DIM_LINE, text_color: tuple = COLOR_DIM_TEXT,
               text_dx: float = 0.0):
    """Draws a horizontal engineering dimension with extension lines, arrows, and masked text."""
    if x1 > x2:
        x1, x2 = x2, x1
    if ext_y1 is not None and ext_y2 is not None:
        draw.line([(x1, ext_y1), (x1, ext_y2)], fill=color, width=1)
        draw.line([(x2, ext_y1), (x2, ext_y2)], fill=color, width=1)
    draw.line([(x1, y), (x2, y)], fill=color, width=1)
    draw_arrowhead(draw, x1, y, 0.0, size=6.0, color=color)
    draw_arrowhead(draw, x2, y, math.pi, size=6.0, color=color)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    cx = (x1 + x2) / 2 + text_dx
    if text_dx > 0:
        draw.line([(x2, y), (cx - tw / 2 - 4, y)], fill=color, width=1)
    elif text_dx < 0:
        draw.line([(cx + tw / 2 + 4, y), (x1, y)], fill=color, width=1)
    pad = 4
    mask_box = [cx - tw / 2 - pad, y - th / 2 - pad, cx + tw / 2 + pad, y + th / 2 + pad]
    draw.rectangle(mask_box, fill=COLOR_PANEL_BG)
    draw.text((cx - tw / 2, y - th / 2 - 1), text, fill=text_color, font=font)


def draw_dim_v(draw: ImageDraw.ImageDraw, y1: float, y2: float, x: float, lines,
               ext_x1: float = None, ext_x2: float = None, font: ImageFont.ImageFont = FONT_BOLD,
               color: tuple = COLOR_DIM_LINE, text_color: tuple = COLOR_DIM_TEXT,
               text_offset_x: float = 0.0, text_offset_y: float = 0.0):
    """Draws a vertical engineering dimension with stacked text centered or offset."""
    if y1 > y2:
        y1, y2 = y2, y1
    if ext_x1 is not None and ext_x2 is not None:
        draw.line([(ext_x1, y1), (ext_x2, y1)], fill=color, width=1)
        draw.line([(ext_x1, y2), (ext_x2, y2)], fill=color, width=1)
    draw.line([(x, y1), (x, y2)], fill=color, width=1)
    draw_arrowhead(draw, x, y1, math.pi / 2, size=6.5, color=color)
    draw_arrowhead(draw, x, y2, -math.pi / 2, size=6.5, color=color)

    if isinstance(lines, str):
        lines = [lines]

    line_bboxes = [draw.textbbox((0, 0), line, font=font) for line in lines]
    max_tw = max((b[2] - b[0]) for b in line_bboxes)
    line_height = max((b[3] - b[1]) for b in line_bboxes) + 2
    total_th = len(lines) * line_height

    cy = (y1 + y2) / 2 + text_offset_y
    cx = x + text_offset_x
    pad = 3
    mask_box = [cx - max_tw / 2 - pad, cy - total_th / 2 - pad, cx + max_tw / 2 + pad, cy + total_th / 2 + pad]
    draw.rectangle(mask_box, fill=COLOR_PANEL_BG)

    start_y = cy - total_th / 2
    for i, line in enumerate(lines):
        b = line_bboxes[i]
        lw = b[2] - b[0]
        draw.text((cx - lw / 2, start_y + i * line_height), line, fill=text_color, font=font)


def draw_leader_callout(draw: ImageDraw.ImageDraw, tip_x: float, tip_y: float,
                        knee_x: float, knee_y: float, arm_x: float, lines,
                        font: ImageFont.ImageFont = FONT_BOLD, color: tuple = COLOR_DIM_LINE,
                        text_color: tuple = COLOR_DIM_TEXT):
    """Draws a leader callout line pointing to a feature with arrow, knee, horizontal shelf, and masked text."""
    if isinstance(lines, str):
        lines = [lines]
    angle = math.atan2(knee_y - tip_y, knee_x - tip_x)
    draw_arrowhead(draw, tip_x, tip_y, angle + math.pi, size=6.5, color=color)
    draw.line([(tip_x, tip_y), (knee_x, knee_y)], fill=color, width=1)
    draw.line([(knee_x, knee_y), (arm_x, knee_y)], fill=color, width=1)

    line_bboxes = [draw.textbbox((0, 0), l, font=font) for l in lines]
    lh = max((b[3] - b[1]) for b in line_bboxes) + 2
    max_tw = max((b[2] - b[0]) for b in line_bboxes)
    total_h = len(lines) * lh

    if arm_x >= knee_x:
        tx = knee_x + 4
    else:
        tx = arm_x + 4

    ty = knee_y - total_h - 3
    draw.rectangle([tx - 3, ty - 2, tx + max_tw + 3, knee_y - 1], fill=COLOR_PANEL_BG)
    for i, line in enumerate(lines):
        draw.text((tx, ty + i * lh), line, fill=text_color, font=font)


def draw_table(draw: ImageDraw.ImageDraw, x: int, y: int, widths: list, headers: list,
               rows: list, row_height: int = 22, header_height: int = 25,
               alignments: list = None, header_bg: tuple = COLOR_HEADER_BG,
               font_hdr: ImageFont.ImageFont = FONT_SUBHDR, font_row: ImageFont.ImageFont = FONT_REGULAR):
    """Draws a crisp bordered engineering table with alternating row highlights."""
    total_w = sum(widths)
    total_h = header_height + len(rows) * row_height
    if alignments is None:
        alignments = ['left'] * len(widths)

    draw.rectangle([x, y, x + total_w, y + header_height], fill=header_bg, outline=COLOR_PANEL_BORDER)

    col_x = x
    for i, (hdr, w) in enumerate(zip(headers, widths)):
        bbox = draw.textbbox((0, 0), hdr, font=font_hdr)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        ty = y + (header_height - th) / 2 - 1
        align = alignments[i]
        if align == 'center':
            tx = col_x + (w - tw) / 2
        elif align == 'right':
            tx = col_x + w - tw - 6
        else:
            tx = col_x + 6
        draw.text((tx, ty), hdr, fill=COLOR_TEXT_WHITE, font=font_hdr)
        if i > 0:
            draw.line([(col_x, y), (col_x, y + total_h)], fill=COLOR_PANEL_BORDER, width=1)
        col_x += w

    cur_y = y + header_height
    for r_idx, row in enumerate(rows):
        row_bg = COLOR_ROW_ALT if (r_idx % 2 == 1) else COLOR_PANEL_BG
        draw.rectangle([x, cur_y, x + total_w, cur_y + row_height], fill=row_bg, outline=COLOR_PANEL_BORDER)

        col_x = x
        for c_idx, (val, w) in enumerate(zip(row, widths)):
            val_str = str(val)
            text_color = COLOR_TEXT_WHITE
            if "VHF" in val_str or "674.2" in val_str:
                text_color = COLOR_TEXT_GOLD
            elif "UHF" in val_str or "361.0" in val_str:
                text_color = COLOR_TEXT_CYAN
            elif "dBi" in val_str:
                text_color = COLOR_TEXT_GREEN
            elif "PETG" in val_str or "STL" in val_str or ".stl" in val_str:
                text_color = COLOR_TEXT_CYAN
            elif "THHN" in val_str or "bare" in val_str:
                text_color = COLOR_COPPER

            bbox = draw.textbbox((0, 0), val_str, font=font_row)
            tw = bbox[2] - bbox[0]
            th = bbox[3] - bbox[1]
            ty = cur_y + (row_height - th) / 2 - 1
            align = alignments[c_idx]
            if align == 'center':
                tx = col_x + (w - tw) / 2
            elif align == 'right':
                tx = col_x + w - tw - 6
            else:
                tx = col_x + 6
            draw.text((tx, ty), val_str, fill=text_color, font=font_row)
            if c_idx > 0:
                draw.line([(col_x, cur_y), (col_x, cur_y + row_height)], fill=COLOR_PANEL_BORDER, width=1)
            col_x += w
        cur_y += row_height

    draw.rectangle([x, y, x + total_w, y + total_h], outline=COLOR_PANEL_BORDER, width=1)
    return total_h


# -----------------------------------------------------------------------------
# MAIN GENERATOR FUNCTION
# -----------------------------------------------------------------------------
def generate_drawing(output_path: str = OUTPUT_PATH) -> bool:
    """Generates the master 2200 x 1500 px 2D technical drawing PNG (v0.4.0)."""
    print(f"[bt4v_drawing] Initializing canvas: {CANVAS_WIDTH} x {CANVAS_HEIGHT} px...")
    img = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HEIGHT), COLOR_BG)
    draw = ImageDraw.Draw(img)

    # 1. Background Grid (Engineering Blueprint Grid)
    for x in range(0, CANVAS_WIDTH, 25):
        c = COLOR_GRID_MAJOR if (x % 100 == 0) else COLOR_GRID_MINOR
        draw.line([(x, 0), (x, CANVAS_HEIGHT)], fill=c, width=1)
    for y in range(0, CANVAS_HEIGHT, 25):
        c = COLOR_GRID_MAJOR if (y % 100 == 0) else COLOR_GRID_MINOR
        draw.line([(0, y), (CANVAS_WIDTH, y)], fill=c, width=1)

    # 2. Master Canvas Borders
    draw.rectangle([30, 30, CANVAS_WIDTH - 30, CANVAS_HEIGHT - 30], outline=COLOR_FRAME_OUTER, width=3)
    draw.rectangle([36, 36, CANVAS_WIDTH - 36, CANVAS_HEIGHT - 36], outline=COLOR_FRAME_INNER, width=1)

    # 3. Master Title Banner
    banner_box = [38, 38, CANVAS_WIDTH - 38, 92]
    draw.rectangle(banner_box, fill=(7, 21, 44), outline=COLOR_PANEL_BORDER, width=1)

    title_text = "BT4-V 3D PRINTED INDOOR WINDOW TV ANTENNA — 2D TECHNICAL SPECIFICATION"
    sub_text = (
        "4-BAY BOWTIE + VHF-HIGH  |  3.0 mm THHN RETENTION • 105.0 mm BAY PITCH • "
        "700 × 500 mm COMPACT TOP-PANE WINDOW FIT  |  REV v0.4.0"
    )
    draw.text((50, 44), title_text, fill=COLOR_TEXT_WHITE, font=FONT_MAIN_TITLE)
    draw.text((52, 72), sub_text, fill=COLOR_TEXT_CYAN, font=FONT_MAIN_SUB)

    # Badges in title banner
    doc_badge = "DWG NO: DWG-BT4V-001 | REV v0.4.0"
    draw.rectangle([CANVAS_WIDTH - 360, 48, CANVAS_WIDTH - 50, 82], fill=COLOR_HEADER_BG, outline=COLOR_FRAME_OUTER)
    draw.text((CANVAS_WIDTH - 345, 57), doc_badge, fill=COLOR_TEXT_WHITE, font=FONT_MONO_BOLD)

    # -------------------------------------------------------------------------
    # PANEL REGIONS
    # -------------------------------------------------------------------------
    draw.rectangle([42, 100, 1180, 1235], fill=COLOR_PANEL_BG, outline=COLOR_PANEL_BORDER, width=1)
    draw.rectangle([1195, 100, 1475, 1235], fill=COLOR_PANEL_BG, outline=COLOR_PANEL_BORDER, width=1)
    draw.rectangle([42, 1245, 1475, 1462], fill=COLOR_PANEL_BG, outline=COLOR_PANEL_BORDER, width=1)

    # Headers for views
    draw.rectangle([42, 100, 1180, 130], fill=COLOR_HEADER_BG, outline=COLOR_PANEL_BORDER)
    draw.text((54, 106), "VIEW A: FRONT ELEVATION — 700 × 500 mm TOP-PANE WINDOW FIT (SCALE 1:1.3)", fill=COLOR_TEXT_WHITE, font=FONT_PANEL_HDR)

    draw.rectangle([1195, 100, 1475, 130], fill=COLOR_HEADER_BG, outline=COLOR_PANEL_BORDER)
    draw.text((1205, 106), "VIEW B: SIDE PROFILE", fill=COLOR_TEXT_WHITE, font=FONT_PANEL_HDR)

    # -------------------------------------------------------------------------
    # FRONT ELEVATION GEOMETRY (View A — Scale 1:1.3, v0.4.0 Exact Coordinates)
    # -------------------------------------------------------------------------
    SCALE = 1.30
    X_CENTER = 600.0    # Front view spine centerline X
    Y_CENTER = 665.0    # Array & Center Feed Hub midpoint Y (Z = 0.0 mm)

    # Bay centers at exact 105.0 mm pitch (Z = +157.5, +52.5, -52.5, -157.5 mm)
    y_feed_ctr = Y_CENTER                     # Z =   0.0 mm -> 665.0 px
    y_bay2 = Y_CENTER - 52.5 * SCALE          # Z = +52.5 mm -> 596.75 px
    y_bay1 = Y_CENTER - 157.5 * SCALE         # Z = +157.5 mm -> 460.25 px
    y_bay3 = Y_CENTER + 52.5 * SCALE          # Z = -52.5 mm -> 733.25 px
    y_bay4 = Y_CENTER + 157.5 * SCALE         # Z = -157.5 mm -> 869.75 px

    bh = 15.0 * SCALE                         # 30.0 mm active bracket height (±15.0 mm)
    y_bay1_top = y_bay1 - bh                  # Z = +172.5 mm -> 440.75 px
    y_bay4_bot = y_bay4 + bh                  # Z = -172.5 mm -> 889.25 px
    y_cap_top = y_bay1_top - 30.0 * SCALE     # Z = +202.5 mm -> 401.75 px (+45 mm above Bay 1)
    y_cap_eyelet = y_bay1_top - 23.0 * SCALE  # Z = +195.5 mm -> 410.85 px

    # True v0.4.0 array outer envelope (674.2 x 470.0 mm) & 700 x 500 mm upper window pane
    # VHF wire tips: ±73.5 mm vertical (147 mm tine spread); outer strut tip: ±77.5 mm -> Z = ±235.0 mm (470.0 mm height)
    vhf_wire_dy = 73.5 * SCALE                # 95.55 px (147.0 mm tine spread)
    vhf_strut_top_dy = 77.5 * SCALE           # 100.75 px (Z = ±235.0 mm outer strut edge)
    y_arr_top = y_bay1 - vhf_strut_top_dy     # Z = +235.0 mm -> 359.5 px (32.5 mm above Hanging Cap!)
    y_arr_bot = y_bay4 + vhf_strut_top_dy     # Z = -235.0 mm -> 970.5 px (470.0 mm true tip-to-tip height)

    # 700 x 500 mm (70 x 50 cm) clear upper window pane envelope
    win_half_w = 350.0 * SCALE                # 455.0 px
    win_x1 = X_CENTER - win_half_w            # 145.0 px
    win_x2 = X_CENTER + win_half_w            # 1055.0 px
    y_win_top = y_arr_top                     # 359.5 px (top window frame where hooks attach)
    y_win_bot = y_win_top + 500.0 * SCALE     # 1009.5 px (500.0 mm mid-window sash lock -> 30.0 mm margin)

    # Render subtle dashed 700 x 500 mm upper window pane & mid-window sash lock bar
    draw_dashed_rect(draw, win_x1, y_win_top, win_x2, y_win_bot, color=COLOR_WINDOW_ENV, dash=9.0, gap=5.0, width=2)
    draw.rectangle([win_x1, y_win_bot, win_x2, y_win_bot + 16], fill=(32, 26, 38), outline=COLOR_SASH_LOCK, width=1)
    sash_lbl = "500.0 mm MID-WINDOW SASH LOCK & LOWER INSECT SCREEN BOUNDARY (30.0 mm CLEAR VERTICAL MARGIN)"
    sb = draw.textbbox((0, 0), sash_lbl, font=FONT_TINY_BOLD)
    draw.text((X_CENTER - (sb[2] - sb[0]) / 2, y_win_bot + 3), sash_lbl, fill=COLOR_TEXT_GOLD, font=FONT_TINY_BOLD)

    # Centerline
    draw_centerline(draw, X_CENTER, 145, X_CENTER, 1218, color=COLOR_CENTERLINE, width=1)

    # 1. Spine Segments (2 segments: Bay 1–2 & Bay 3–4; 30 mm wide x 75 mm active, 20 x 30 mm mid waist)
    sw = 15.0 * SCALE
    waist_w = 10.0 * SCALE
    waist_h = 15.0 * SCALE
    for y_seg_top, y_seg_bot in [(y_bay1 + bh, y_bay2 - bh), (y_bay3 + bh, y_bay4 - bh)]:
        y_seg_mid = (y_seg_top + y_seg_bot) / 2.0
        draw.rectangle([X_CENTER - sw, y_seg_top, X_CENTER + sw, y_seg_mid - waist_h],
                       fill=COLOR_PLASTIC_FILL, outline=COLOR_PLASTIC_OUTLINE, width=2)
        draw.rectangle([X_CENTER - waist_w, y_seg_mid - waist_h, X_CENTER + waist_w, y_seg_mid + waist_h],
                       fill=COLOR_PLASTIC_FILL, outline=COLOR_PLASTIC_OUTLINE, width=2)
        draw.rectangle([X_CENTER - sw, y_seg_mid + waist_h, X_CENTER + sw, y_seg_bot],
                       fill=COLOR_PLASTIC_FILL, outline=COLOR_PLASTIC_OUTLINE, width=2)

    # 2. Slim Center Feed Hub (40 x 18 x 85 mm, 75 mm active between Bay 2 & Bay 3 — NO recessed balun cavity)
    cf_ext_w = 15.0 * SCALE
    draw.rectangle([X_CENTER - cf_ext_w, y_bay2 + bh, X_CENTER + cf_ext_w, y_bay3 - bh],
                   fill=COLOR_PLASTIC_FILL, outline=COLOR_PLASTIC_OUTLINE, width=2)
    cfw = 20.0 * SCALE
    cfh = 19.0 * SCALE
    draw.rectangle([X_CENTER - cfw, y_feed_ctr - cfh, X_CENTER + cfw, y_feed_ctr + cfh],
                   fill=COLOR_PLASTIC_FILL, outline=COLOR_PLASTIC_OUTLINE, width=2)

    # 3. Whisker Bay Brackets (4 bays: 50 mm wide x 30 mm active height + 10 mm tenon = 40 mm)
    bw = 25.0 * SCALE
    for y_b in [y_bay1, y_bay2, y_bay3, y_bay4]:
        draw.rectangle([X_CENTER - bw, y_b - bh, X_CENTER + bw, y_b + bh],
                       fill=COLOR_PLASTIC_FILL, outline=COLOR_PLASTIC_OUTLINE, width=2)
        # 5.0 x 2.2 mm central zip-tie strain-relief slot at X = 0, Z_local = 23 mm (8 mm above center)
        y_b_slot = y_b - 8.0 * SCALE
        draw.rectangle([X_CENTER - 2.5 * SCALE, y_b_slot - 1.5, X_CENTER + 2.5 * SCALE, y_b_slot + 1.5],
                       fill=COLOR_BG, outline=COLOR_PLASTIC_DETAIL, width=1)

    # Lower Center Feed 5.0 x 2.2 mm zip-tie strain-relief slot (Z_local = 16 mm above bottom)
    y_cf_slot = (y_bay3 - bh) - 16.0 * SCALE
    draw.rectangle([X_CENTER - 2.5 * SCALE, y_cf_slot - 1.5, X_CENTER + 2.5 * SCALE, y_cf_slot + 1.5],
                   fill=COLOR_BG, outline=COLOR_PLASTIC_DETAIL, width=1)

    # 4. Top Hanging Cap (44 x 18 x 30 mm, tucked 32.5 mm below Bay 1 upper VHF tips)
    cw = 22.0 * SCALE
    draw.polygon([
        (X_CENTER - 11.0 * SCALE, y_bay1_top),
        (X_CENTER - cw, y_bay1_top - 10 * SCALE),
        (X_CENTER - cw, y_cap_top),
        (X_CENTER + cw, y_cap_top),
        (X_CENTER + cw, y_bay1_top - 10 * SCALE),
        (X_CENTER + 11.0 * SCALE, y_bay1_top)
    ], fill=COLOR_PLASTIC_FILL, outline=COLOR_PLASTIC_OUTLINE)

    for sign in [-1, 1]:
        ey_x = X_CENTER + sign * 15.0 * SCALE
        draw.ellipse([ey_x - 4.5, y_cap_eyelet - 4.5, ey_x + 4.5, y_cap_eyelet + 4.5],
                     fill=COLOR_BG, outline=COLOR_EYELET_RING, width=2)
        # Suspension cords hook right inside the 32.5 mm tucked pocket up to y_win_top
        draw.line([(ey_x, y_cap_eyelet - 4.5), (ey_x, y_win_top)], fill=COLOR_EYELET_RING, width=2)
        draw.ellipse([ey_x - 3, y_win_top - 3, ey_x + 3, y_win_top + 3], fill=COLOR_WINDOW_ENV, outline=COLOR_TEXT_WHITE)

    # 5. All 7 Modular Spine M3 Interlock Bolts (Ø3.3 mm at +5.0 mm above each joint plane)
    joint_ys = [
        y_bay1_top - 5.0 * SCALE,          # Joint 1: Cap / Bay 1
        (y_bay1 + bh) - 5.0 * SCALE,       # Joint 2: Bay 1 / Seg 1
        y_bay2 - bh - 5.0 * SCALE,         # Joint 3: Seg 1 / Bay 2
        (y_bay2 + bh) - 5.0 * SCALE,       # Joint 4: Bay 2 / Center Feed
        y_bay3 - bh - 5.0 * SCALE,         # Joint 5: Center Feed / Bay 3
        (y_bay3 + bh) - 5.0 * SCALE,       # Joint 6: Bay 3 / Seg 2
        y_bay4 - bh - 5.0 * SCALE,         # Joint 7: Seg 2 / Bay 4
    ]
    for jy in joint_ys:
        draw.ellipse([X_CENTER - 3.0, jy - 3.0, X_CENTER + 3.0, jy + 3.0],
                     fill=COLOR_HARDWARE, outline=(40, 55, 75), width=1)

    # 6. Phase Crossover Spacers (2 places: 35 x 12 x 30 mm at mid-span of Spine Segs 1 & 2)
    y_xo1 = (y_bay1 + y_bay2) / 2.0
    y_xo2 = (y_bay3 + y_bay4) / 2.0
    xow = 17.5 * SCALE
    xoh = 15.0 * SCALE
    for y_xo in [y_xo1, y_xo2]:
        draw.rectangle([X_CENTER - xow, y_xo - xoh, X_CENTER + xow, y_xo + xoh],
                       fill=(28, 70, 130), outline=(110, 185, 255), width=2)
        draw.line([(X_CENTER - 12.5 * SCALE, y_xo - xoh), (X_CENTER + 12.5 * SCALE, y_xo + xoh)], fill=COLOR_PLASTIC_DETAIL, width=1)
        draw.line([(X_CENTER + 12.5 * SCALE, y_xo - xoh), (X_CENTER - 12.5 * SCALE, y_xo + xoh)], fill=COLOR_PLASTIC_DETAIL, width=1)

    # 7. Straight 25.0 mm (X = ±12.5 mm) 3.0 mm OD THHN Phase Lines (370 mm cut) + 10–12 mm Bare Windows
    pl_x1 = X_CENTER - 12.5 * SCALE
    pl_x2 = X_CENTER + 12.5 * SCALE
    y_phase_top = Y_CENTER - 185.0 * SCALE
    y_phase_bot = Y_CENTER + 185.0 * SCALE

    draw.line([(pl_x1, y_phase_top), (pl_x1, y_xo1 - xoh)], fill=COLOR_THHN_JACKET, width=4)
    draw.line([(pl_x2, y_phase_top), (pl_x2, y_xo1 - xoh)], fill=COLOR_THHN_JACKET, width=4)

    draw.line([(pl_x1, y_xo1 - xoh), (pl_x2, y_xo1 + xoh)], fill=COLOR_THHN_JACKET, width=4)
    draw_dashed_line(draw, pl_x2, y_xo1 - xoh, pl_x1, y_xo1 + xoh, color=COLOR_COPPER_REAR, dash=4, gap=3, width=3)

    draw.line([(pl_x1, y_xo1 + xoh), (pl_x1, y_xo2 - xoh)], fill=COLOR_THHN_JACKET, width=4)
    draw.line([(pl_x2, y_xo1 + xoh), (pl_x2, y_xo2 - xoh)], fill=COLOR_THHN_JACKET, width=4)

    draw.line([(pl_x1, y_xo2 - xoh), (pl_x2, y_xo2 + xoh)], fill=COLOR_THHN_JACKET, width=4)
    draw_dashed_line(draw, pl_x2, y_xo2 - xoh, pl_x1, y_xo2 + xoh, color=COLOR_COPPER_REAR, dash=4, gap=3, width=3)

    draw.line([(pl_x1, y_xo2 + xoh), (pl_x1, y_phase_bot)], fill=COLOR_THHN_JACKET, width=4)
    draw.line([(pl_x2, y_xo2 + xoh), (pl_x2, y_phase_bot)], fill=COLOR_THHN_JACKET, width=4)

    # 8. Bowtie Whiskers (333 mm VHF @ 25.5° / 175 mm UHF @ 32.5°) & 24 × 164.0 mm Backing Struts
    # True spans: VHF = 674.2 mm (±337.1 mm from X_CENTER), UHF = 361.0 mm (±180.5 mm from X_CENTER)
    vhf_dx = (337.1 - 12.5) * SCALE          # 421.98 px from phase line -> tip at ±438.23 px (674.2 mm)
    vhf_dy = vhf_wire_dy                     # 95.55 px -> 147.0 mm tine spread
    uhf_dx = (180.5 - 12.5) * SCALE          # 218.40 px from phase line -> tip at ±234.65 px (361.0 mm)
    uhf_dy = 49.0 * SCALE                    # 63.70 px -> 98.0 mm tine spread

    def draw_bowtie(y_apex: float, dx: float, dy: float, is_vhf: bool):
        # 164.0 mm Full-Length Backing Struts (160 mm active + 4 mm tenon) behind all 4 arms
        for sign_x in [-1, 1]:
            apex_x = pl_x1 if sign_x == -1 else pl_x2
            root_x = X_CENTER + sign_x * bw
            for sign_y in [-1, 1]:
                root_y = y_apex + sign_y * (dy * (12.5 * SCALE) / dx)
                tip_x = apex_x + sign_x * dx
                tip_y = y_apex + sign_y * dy
                draw.line([(root_x, root_y), (tip_x, tip_y)], fill=COLOR_PLASTIC_OUTLINE, width=8)
                draw.line([(root_x, root_y), (tip_x, tip_y)], fill=COLOR_PLASTIC_FILL, width=6)
                # For 333 mm VHF arms, render mid-arm 4.0 mm tenon/mortise interlock between the 2 × 164 mm struts
                if is_vhf:
                    jx = (root_x + tip_x) / 2.0
                    jy = (root_y + tip_y) / 2.0
                    draw.rectangle([jx - 4, jy - 4, jx + 4, jy + 4],
                                   fill=COLOR_PLASTIC_FILL, outline=COLOR_TEXT_CYAN, width=1)

        # 3.0 mm OD THHN insulated whisker arms
        draw.line([(pl_x1, y_apex), (pl_x1 - dx, y_apex - dy)], fill=COLOR_THHN_JACKET, width=3)
        draw.line([(pl_x1, y_apex), (pl_x1 - dx, y_apex + dy)], fill=COLOR_THHN_JACKET, width=3)
        draw.line([(pl_x2, y_apex), (pl_x2 + dx, y_apex - dy)], fill=COLOR_THHN_JACKET, width=3)
        draw.line([(pl_x2, y_apex), (pl_x2 + dx, y_apex + dy)], fill=COLOR_THHN_JACKET, width=3)

    draw_bowtie(y_bay1, vhf_dx, vhf_dy, is_vhf=True)   # Bay 1 (VHF-High: 333 mm arms, 674.2 mm span)
    draw_bowtie(y_bay2, uhf_dx, uhf_dy, is_vhf=False)  # Bay 2 (UHF: 175 mm arms, 361.0 mm span)
    draw_bowtie(y_bay3, uhf_dx, uhf_dy, is_vhf=False)  # Bay 3 (UHF: 175 mm arms, 361.0 mm span)
    draw_bowtie(y_bay4, vhf_dx, vhf_dy, is_vhf=True)   # Bay 4 (VHF-High: 333 mm arms, 674.2 mm span)

    # 9. Stepped 1.5 mm Bare-Copper Saddles (10–12 mm stripped 2.05 mm windows) & X = ±9.5 mm M4 Clamps
    win_half_z = 5.5 * SCALE
    for y_st in [y_bay1, y_bay2, y_feed_ctr, y_bay3, y_bay4]:
        for sign in [-1, 1]:
            wx = X_CENTER + sign * 12.5 * SCALE
            mx = X_CENTER + sign * 9.5 * SCALE   # Tangent-offset 19.0 mm bolt pitch!
            # Stepped 1.5 mm saddle & bright 2.05 mm bare-copper stripped window
            draw.rectangle([wx - 2.5, y_st - win_half_z, wx + 2.5, y_st + win_half_z],
                           fill=COLOR_PLASTIC_DETAIL, outline=COLOR_PLASTIC_OUTLINE, width=1)
            draw.line([(wx, y_st - win_half_z), (wx, y_st + win_half_z)], fill=COLOR_COPPER, width=3)
            # Ø9.0 mm M4 flat washer & M4 × 20 mm Phillips pan-head screw at X = ±9.5 mm
            r_wshr = 4.5 * SCALE
            draw.ellipse([mx - r_wshr, y_st - r_wshr, mx + r_wshr, y_st + r_wshr],
                         fill=(185, 198, 215), outline=COLOR_TEXT_WHITE, width=1)
            draw.ellipse([mx - 3.2, y_st - 3.2, mx + 3.2, y_st + 3.2],
                         fill=COLOR_HARDWARE, outline=(40, 50, 65), width=1)
            draw.line([(mx - 2, y_st), (mx + 2, y_st)], fill=(35, 45, 60), width=1)
            draw.line([(mx, y_st - 2), (mx, y_st + 2)], fill=(35, 45, 60), width=1)

    # 10. Free-Hanging Ø20.5 mm Cone-Shaped RCA VH101R Balun & Lower-Spine Zip-Tie RG6 Coax
    m4_l_x = X_CENTER - 9.5 * SCALE
    m4_r_x = X_CENTER + 9.5 * SCALE
    cone_top_y = y_feed_ctr + 9.0 * SCALE
    cone_bot_y = y_feed_ctr + 32.0 * SCALE
    cone_top_hw = 6.5 * SCALE
    cone_bot_hw = 10.25 * SCALE  # Exact 20.5 mm max cone diameter

    # Twin-lead fork leads from X = ±9.5 mm M4 posts to free-hanging cone top
    draw.line([(m4_l_x, y_feed_ctr + 3), (X_CENTER - 4.0 * SCALE, cone_top_y)], fill=COLOR_BALUN_ACCENT, width=2)
    draw.line([(m4_r_x, y_feed_ctr + 3), (X_CENTER + 4.0 * SCALE, cone_top_y)], fill=COLOR_BALUN_ACCENT, width=2)

    # Tapered cone housing (free-hanging in front of spine)
    draw.polygon([
        (X_CENTER - cone_top_hw, cone_top_y),
        (X_CENTER + cone_top_hw, cone_top_y),
        (X_CENTER + cone_bot_hw, cone_bot_y),
        (X_CENTER - cone_bot_hw, cone_bot_y),
    ], fill=COLOR_BALUN_BODY, outline=COLOR_BALUN_ACCENT)
    vh_bbox = draw.textbbox((0, 0), "VH101R", font=FONT_TINY_BOLD)
    vh_tw = vh_bbox[2] - vh_bbox[0]
    vh_y = cone_bot_y - 13
    draw.rectangle([X_CENTER - vh_tw / 2 - 3, vh_y - 1, X_CENTER + vh_tw / 2 + 3, vh_y + 10],
                   fill=(18, 32, 52), outline=COLOR_BALUN_ACCENT, width=1)
    draw.text((X_CENTER - vh_tw / 2, vh_y), "VH101R", fill=COLOR_TEXT_WHITE, font=FONT_TINY_BOLD)

    # Downward F-connector + RG6 coaxial cable anchored to lower-spine zip-tie slots
    f_bot_y = cone_bot_y + 7.0 * SCALE
    draw.rectangle([X_CENTER - 3.5 * SCALE, cone_bot_y, X_CENTER + 3.5 * SCALE, f_bot_y],
                   fill=COLOR_BALUN_ACCENT, outline=COLOR_TEXT_WHITE, width=1)
    draw.line([(X_CENTER, f_bot_y), (X_CENTER, y_bay4_bot + 22)], fill=COLOR_COAX, width=5)
    draw.line([(X_CENTER, f_bot_y), (X_CENTER, y_bay4_bot + 22)], fill=COLOR_COAX_HL, width=2)
    # Nylon zip-tie bands across RG6 coax at Bay 3 & Bay 4 central slots
    for y_zt in [y_bay3 - 8.0 * SCALE, y_bay4 - 8.0 * SCALE]:
        draw.rectangle([X_CENTER - 5, y_zt - 2, X_CENTER + 5, y_zt + 2], fill=COLOR_TEXT_GOLD)

    # -------------------------------------------------------------------------
    # FRONT VIEW DIMENSIONS & CALLOUTS (Zero Overlaps)
    # -------------------------------------------------------------------------
    vhf_left_x = pl_x1 - vhf_dx   # 161.77 px
    vhf_right_x = pl_x2 + vhf_dx  # 1038.23 px
    uhf_left_x = pl_x1 - uhf_dx   # 365.35 px
    uhf_right_x = pl_x2 + uhf_dx  # 834.65 px

    # 1. Stacked Horizontal Span Dimensions at Top (700.0 mm Pane, 674.2 mm VHF, 361.0 mm UHF)
    draw_dim_h(draw, win_x1, win_x2, 154.0,
               "700.0 mm (70 cm UPPER WINDOW PANE — 12.9 mm CLEARANCE PER SIDE)",
               ext_y1=y_win_top - 4, ext_y2=148.0, color=COLOR_WINDOW_ENV, text_color=COLOR_TEXT_GREEN)

    draw_dim_h(draw, vhf_left_x, vhf_right_x, 186.0,
               "674.2 mm (VHF-HI TRUE OVERALL TIP-TO-TIP WIDTH)",
               ext_y1=y_arr_top - 4, ext_y2=180.0)

    draw_dim_h(draw, uhf_left_x, uhf_right_x, 218.0,
               "361.0 mm (UHF BOWTIE TRUE OVERALL WIDTH — BAYS 2 & 3)",
               ext_y1=232.0, ext_y2=212.0, font=FONT_SMALL_BOLD)
    draw_dashed_line(draw, uhf_left_x, 232.0, uhf_left_x, y_bay2 - uhf_dy - 6, color=COLOR_PROJECTION, dash=3, gap=4, width=1)
    draw_dashed_line(draw, uhf_right_x, 232.0, uhf_right_x, y_bay2 - uhf_dy - 6, color=COLOR_PROJECTION, dash=3, gap=4, width=1)

    # Explicit 12.9 mm lateral clearance badges cleanly ABOVE the top window dashed frame
    draw.rectangle([win_x1 - 2, y_win_top - 18, win_x1 + 48, y_win_top - 5], fill=COLOR_PANEL_BG)
    draw.text((win_x1, y_win_top - 17), "12.9 mm", fill=COLOR_TEXT_GREEN, font=FONT_TINY_BOLD)
    r_clr_box = draw.textbbox((0, 0), "12.9 mm", font=FONT_TINY_BOLD)
    rw_clr = r_clr_box[2] - r_clr_box[0]
    draw.rectangle([win_x2 - rw_clr - 2, y_win_top - 18, win_x2 + 2, y_win_top - 5], fill=COLOR_PANEL_BG)
    draw.text((win_x2 - rw_clr, y_win_top - 17), "12.9 mm", fill=COLOR_TEXT_GREEN, font=FONT_TINY_BOLD)

    # 2. Hanging Cap Eyelet Pitch (30.0 mm) & 32.5 mm Tucked Cap Dimension
    draw_dim_h(draw, X_CENTER - 15.0 * SCALE, X_CENTER + 15.0 * SCALE, y_cap_top - 15.0,
               "30.0 mm EYELETS",
               ext_y1=y_cap_eyelet - 6, ext_y2=y_cap_top - 20.0, font=FONT_TINY_BOLD, text_dx=78.0)

    draw_dim_v(draw, y_arr_top, y_cap_top, X_CENTER - 44.0,
               ["32.5 mm", "CAP TUCK"],
               ext_x1=X_CENTER - cw - 3, ext_x2=X_CENTER - 50.0,
               font=FONT_TINY_BOLD, text_offset_x=-38.0)

    # 3. 19.0 mm M4 Bolt Pitch & 25.0 mm THHN Phase Pitch (in open V-corridor below Bay 4, Y = 954 & 980)
    draw_dim_h(draw, X_CENTER - 9.5 * SCALE, X_CENTER + 9.5 * SCALE, y_bay4_bot + 65.0,
               "19.0 mm M4 PITCH (X = ±9.5 mm)",
               ext_y1=y_bay4 + 8, ext_y2=y_bay4_bot + 70.0, font=FONT_TINY_BOLD,
               text_color=COLOR_TEXT_GOLD, text_dx=112.0)

    draw_dim_h(draw, pl_x1, pl_x2, y_bay4_bot + 91.0,
               "25.0 mm THHN PHASE PITCH (X = ±12.5 mm)",
               ext_y1=y_phase_bot + 3, ext_y2=y_bay4_bot + 96.0, font=FONT_TINY_BOLD,
               text_dx=130.0)

    # 4. VHF Tine Spread (147 mm) & UHF Tine Spread (98 mm)
    draw_dim_v(draw, y_bay1 - vhf_dy, y_bay1 + vhf_dy, vhf_left_x + 36.0,
               ["147 mm", "TINE", "SPREAD"],
               ext_x1=vhf_left_x + 2, ext_x2=vhf_left_x + 42.0, font=FONT_SMALL_BOLD)

    draw_dim_v(draw, y_bay2 - uhf_dy, y_bay2 + uhf_dy, uhf_left_x - 38.0,
               ["98 mm", "SPREAD"],
               ext_x1=uhf_left_x - 4, ext_x2=uhf_left_x - 44.0, font=FONT_SMALL_BOLD)

    # 5. Active Bay Pitch Dimensions (105.0 mm × 3 = 315.0 mm Active Span, right of window)
    dim_pitch_x = 1094.0
    for yb_a, yb_b in [(y_bay1, y_bay2), (y_bay2, y_bay3), (y_bay3, y_bay4)]:
        draw_dim_v(draw, yb_a, yb_b, dim_pitch_x,
                   ["105.0", "PITCH"],
                   ext_x1=X_CENTER + bw + 6, ext_x2=dim_pitch_x + 5, font=FONT_SMALL_BOLD)

    dim_total_span_x = 1150.0
    draw_dim_v(draw, y_bay1, y_bay4, dim_total_span_x,
               ["315.0 mm", "ACTIVE", "BAY SPAN"],
               ext_x1=dim_pitch_x + 7, ext_x2=dim_total_span_x + 5, font=FONT_SMALL_BOLD)

    # 6. Overall Window Height (500.0 mm) & True Array Height (470.0 mm) + 30.0 mm Margin (staggered vertically)
    draw_dim_v(draw, y_win_top, y_win_bot, 66.0,
               ["500.0 mm", "TOP PANE"],
               ext_x1=win_x1 - 4, ext_x2=60.0, font=FONT_SMALL_BOLD,
               color=COLOR_WINDOW_ENV, text_color=COLOR_TEXT_GREEN, text_offset_y=-115.0)

    draw_dim_v(draw, y_arr_top, y_arr_bot, 116.0,
               ["470.0 mm", "OVERALL", "HEIGHT"],
               ext_x1=vhf_left_x - 4, ext_x2=110.0, font=FONT_SMALL_BOLD, text_offset_y=95.0)

    draw_dim_v(draw, y_arr_bot, y_win_bot, 195.0,
               ["30.0 mm MARGIN"],
               ext_x1=155.0, ext_x2=201.0, font=FONT_TINY_BOLD,
               color=COLOR_SASH_LOCK, text_color=COLOR_TEXT_GOLD, text_offset_x=58.0)

    # 7. Leader Callouts in Open Blueprint Whitespace (Zero Line/Text Collisions)
    # Bay 1 VHF Bowtie (above upper-left VHF arm, cleanly left of X = 365 UHF projection line)
    draw_leader_callout(draw, vhf_left_x + 70, y_bay1 - vhf_dy * 0.80,
                        146.0, 304.0, 356.0,
                        ["BAY 1: VHF-HI BOWTIE (674.2 mm)",
                         "333 mm ARM | 25.5° | 3.0 mm THHN"], font=FONT_SMALL_BOLD)

    # 24 x 164.0 mm Backing Struts (above upper-right VHF arm, cleanly right of X = 835 UHF projection line)
    sup_r_x = pl_x2 + vhf_dx * 0.62
    sup_r_y = y_bay1 - vhf_dy * 0.62
    draw_leader_callout(draw, sup_r_x, sup_r_y,
                        844.0, 304.0, 1054.0,
                        ["24× BACKING STRUTS (164×12×8 mm)",
                         "BT4V_Bowtie_Backing.stl",
                         "2/ARM VHF (333) • 1/ARM UHF (175)"], font=FONT_SMALL_BOLD)

    # Phase Crossover Spacer (in clean right corridor between Bay 1 & Bay 2, Y ~ 528.5)
    draw_leader_callout(draw, X_CENTER + xow, y_xo1,
                        848.0, 528.5, 1046.0,
                        ["180° PHASE CROSSOVER",
                         "3.0 mm THHN | ≥5.0 mm GAP"], font=FONT_SMALL_BOLD)

    # Center Feed Hub & Free-Hanging VH101R (left of Hub, Y = 665, completely clear between Bay 2 & 3)
    draw_leader_callout(draw, X_CENTER - cfw, y_feed_ctr,
                        X_CENTER - cfw - 45, y_feed_ctr + 8, X_CENTER - cfw - 320,
                        ["SLIM CENTER FEED HUB (40×18×85 mm)",
                         "X=±9.5 mm M4 POSTS + 1.5 mm SADDLES",
                         "FREE-HANGING Ø20.5 mm CONE VH101R"], font=FONT_SMALL_BOLD)

    # Bay 2 & 3 UHF Bowtie (right of Bay 3, Y ~ 775)
    draw_leader_callout(draw, uhf_right_x - 35, y_bay3 + uhf_dy * 0.55,
                        848.0, y_bay3 + 48, 1046.0,
                        ["BAYS 2 & 3: UHF BOWTIE",
                         "175 mm ARM | 32.5° | 98 TINE"], font=FONT_SMALL_BOLD)

    # Stripped Contact Window & Offset Clamp (left below sash lock, Y ~ 1105)
    draw_leader_callout(draw, vhf_left_x + 115, y_bay4 + vhf_dy * 0.68,
                        165.0, 1105.0, 445.0,
                        ["BAY 4: VHF-HI BOWTIE (Z = -157.5 mm)",
                         "676 mm THHN CUT | 10–12 mm BARE APEX",
                         "ON STEPPED 1.5 mm CLAMPING SADDLE"], font=FONT_SMALL_BOLD)

    # Lower-Spine Zip-Tie Strain Relief & Daisy-Chained Struts (right below sash lock, Y ~ 1105)
    draw_leader_callout(draw, pl_x2 + vhf_dx * 0.48, y_bay4 + vhf_dy * 0.48,
                        765.0, 1105.0, 1060.0,
                        ["DAISY-CHAINED 164 mm VHF STRUTS",
                         "4.0 mm TENON / 4.2 mm TIP MORTISE",
                         "FITS 180×180 mm+ PRINT BEDS FLAT"], font=FONT_SMALL_BOLD)

    # Flare angle indicators
    draw.arc([pl_x2 + 24, y_bay1 - 20, pl_x2 + 70, y_bay1 + 20], start=-13, end=13, fill=COLOR_DIM_LINE, width=1)
    draw.text((pl_x2 + 74, y_bay1 - 6), "25.5°", fill=COLOR_TEXT_CYAN, font=FONT_SMALL_BOLD)

    draw.arc([pl_x2 + 24, y_bay2 - 20, pl_x2 + 70, y_bay2 + 20], start=-16, end=16, fill=COLOR_DIM_LINE, width=1)
    draw.text((pl_x2 + 74, y_bay2 - 6), "32.5°", fill=COLOR_TEXT_CYAN, font=FONT_SMALL_BOLD)

    # -------------------------------------------------------------------------
    # SIDE PROFILE VIEW (View B — Slim 18.0 mm Hub, Free-Hanging Cone VH101R, 7× M3)
    # -------------------------------------------------------------------------
    X_SIDE_CTR = 1272.0  # Positioned to leave clean +Y callout lane on right of View B

    # Orthographic Projection Lines
    proj_ys = [y_arr_top, y_cap_top, y_bay1, y_xo1, y_bay2, y_feed_ctr, y_bay3, y_xo2, y_bay4, y_arr_bot]
    for py in proj_ys:
        draw_dashed_line(draw, 1170, py, 1178, py, color=COLOR_PROJECTION, dash=2, gap=2, width=1)
        draw_dashed_line(draw, 1198, py, 1238, py, color=COLOR_PROJECTION, dash=3, gap=3, width=1)

    draw_centerline(draw, X_SIDE_CTR, 145, X_SIDE_CTR, 1218, color=COLOR_CENTERLINE, width=1)

    x_front_face = X_SIDE_CTR + 7.0 * SCALE          # +Y front face (wires, screws, free-hanging balun)
    x_rear_spine = X_SIDE_CTR - 7.0 * SCALE          # -Y face of 14.0 mm Spine Segments
    x_rear_18 = x_front_face - 18.0 * SCALE          # Uniform -Y face of 18.0 mm Hub, Brackets & Cap!

    # 1. Modular Spine Profile (14.0 mm Spine Segments)
    draw.rectangle([x_rear_spine, y_bay1_top, x_front_face, y_bay4_bot],
                   fill=COLOR_PLASTIC_FILL, outline=COLOR_PLASTIC_DETAIL, width=1)

    # 2. Slimmed 18.0 mm Center Feed Hub (40 x 18 x 85 mm — flush with 18.0 mm Bay Brackets, NO recessed pocket!)
    draw.rectangle([x_rear_18, y_bay2 + bh, x_front_face, y_bay3 - bh],
                   fill=COLOR_PLASTIC_FILL, outline=COLOR_PLASTIC_OUTLINE, width=2)

    # 3. Bay Brackets Side Profile (18.0 mm depth) + M4 x 20 mm Clamps & Captured Nuts
    for y_b in [y_bay1, y_bay2, y_bay3, y_bay4]:
        draw.rectangle([x_rear_18, y_b - bh, x_front_face, y_b + bh],
                       fill=COLOR_PLASTIC_FILL, outline=COLOR_PLASTIC_OUTLINE, width=2)
        # M4 x 20 mm round/pan-head screw (+Y), shank, and rear 7.2 x 3.5 mm captured hex nut (-Y)
        draw.pieslice([x_front_face - 2, y_b - 4, x_front_face + 6, y_b + 4], start=-90, end=90, fill=COLOR_HARDWARE)
        draw.line([(x_rear_18, y_b), (x_front_face, y_b)], fill=COLOR_HARDWARE, width=2)
        draw.rectangle([x_rear_18, y_b - 3.5, x_rear_18 + 4.5, y_b + 3.5], fill=COLOR_HARDWARE)
        draw.ellipse([x_front_face + 2, y_b - 2.5, x_front_face + 7, y_b + 2.5], fill=COLOR_COPPER)

    # Center Feed M4 x 20 mm terminal clamp (+Y screw head & rear -Y nut pocket)
    draw.pieslice([x_front_face - 2, y_feed_ctr - 4, x_front_face + 6, y_feed_ctr + 4],
                  start=-90, end=90, fill=COLOR_HARDWARE)
    draw.line([(x_rear_18, y_feed_ctr), (x_front_face, y_feed_ctr)], fill=COLOR_HARDWARE, width=2)
    draw.rectangle([x_rear_18, y_feed_ctr - 3.5, x_rear_18 + 4.5, y_feed_ctr + 3.5], fill=COLOR_HARDWARE)

    # 4. Top Hanging Cap Side Profile (18.0 mm depth, flush with Bay Brackets & Center Feed Hub)
    draw.rectangle([x_rear_18, y_cap_top, x_front_face, y_bay1_top],
                   fill=COLOR_PLASTIC_FILL, outline=COLOR_PLASTIC_OUTLINE, width=2)
    draw.ellipse([X_SIDE_CTR - 4, y_cap_eyelet - 4, X_SIDE_CTR + 4, y_cap_eyelet + 4],
                 fill=COLOR_BG, outline=COLOR_EYELET_RING, width=2)
    draw.line([(X_SIDE_CTR, y_cap_eyelet - 4), (X_SIDE_CTR, y_win_top)], fill=COLOR_EYELET_RING, width=2)

    # 5. All 7 M3 Captured-Nut Spine Joints (2 x M3x14/16 on 14 mm Spine Segs; 5 x M3x20 on 18 mm parts)
    m3_joints = [
        (y_bay1_top - 5.0 * SCALE, x_rear_18),          # Cap (18 mm -> M3x20)
        ((y_bay1 + bh) - 5.0 * SCALE, x_rear_18),       # Bay 1 (18 mm -> M3x20)
        (y_bay2 - bh - 5.0 * SCALE, x_rear_spine),      # Seg 1 (14 mm -> M3x14/16)
        ((y_bay2 + bh) - 5.0 * SCALE, x_rear_18),       # Bay 2 (18 mm -> M3x20)
        (y_bay3 - bh - 5.0 * SCALE, x_rear_18),         # Feed Hub (18 mm -> M3x20)
        ((y_bay3 + bh) - 5.0 * SCALE, x_rear_18),       # Bay 3 (18 mm -> M3x20)
        (y_bay4 - bh - 5.0 * SCALE, x_rear_spine),      # Seg 2 (14 mm -> M3x14/16)
    ]
    for jy, x_rear_j in m3_joints:
        draw.line([(x_rear_j, jy), (x_front_face + 2, jy)], fill=COLOR_TEXT_CYAN, width=2)
        draw.rectangle([x_front_face, jy - 2.5, x_front_face + 3, jy + 2.5], fill=COLOR_HARDWARE)
        draw.rectangle([x_rear_j, jy - 2.8, x_rear_j + 3.5, jy + 2.8], fill=COLOR_TEXT_GOLD)

    # 6. Free-Hanging Ø20.5 mm Tapered Cone RCA VH101R on +Y Front Side + Slack Loop & Zip-Tie Coax
    x_cone_ctr = x_front_face + 19.0 * SCALE
    cone_s_top = y_feed_ctr + 9.0 * SCALE
    cone_s_bot = y_feed_ctr + 32.0 * SCALE
    # Fork leads from +Y M4 clamp post to top of free-hanging cone
    draw.line([(x_front_face + 5, y_feed_ctr), (x_cone_ctr - 3, cone_s_top)], fill=COLOR_BALUN_ACCENT, width=2)
    # Tapered 20.5 mm cone profile
    draw.polygon([
        (x_cone_ctr - 6.0 * SCALE, cone_s_top),
        (x_cone_ctr + 6.0 * SCALE, cone_s_top),
        (x_cone_ctr + 10.25 * SCALE, cone_s_bot),
        (x_cone_ctr - 10.25 * SCALE, cone_s_bot),
    ], fill=COLOR_BALUN_BODY, outline=COLOR_BALUN_ACCENT)
    # Downward F-connector
    y_f_side = cone_s_bot + 7.0 * SCALE
    draw.rectangle([x_cone_ctr - 3.5, cone_s_bot, x_cone_ctr + 3.5, y_f_side],
                   fill=COLOR_BALUN_ACCENT, outline=COLOR_TEXT_WHITE, width=1)

    # RG6 coax slack loop back into lower-spine 5.0 x 2.2 mm zip-tie strain-relief slots
    x_spine_coax = x_front_face + 4.0
    coax_pts = [
        (x_cone_ctr, y_f_side),
        (x_cone_ctr - 2.0, y_f_side + 12.0),
        ((x_cone_ctr + x_spine_coax) / 2.0, y_f_side + 16.0),
        (x_spine_coax + 3.0, y_bay3 - 14.0),
        (x_spine_coax, y_bay3 - 8.0 * SCALE),
        (x_spine_coax, y_bay4 + 65.0),
    ]
    draw.line(coax_pts, fill=COLOR_COAX, width=5, joint="curve")
    draw.line(coax_pts, fill=COLOR_COAX_HL, width=2, joint="curve")

    # Nylon zip-tie loops anchoring RG6 coax to Center Feed & Bay Brackets (3 & 4)
    for y_zt in [y_cf_slot, y_bay3 - 8.0 * SCALE, y_bay4 - 8.0 * SCALE]:
        draw.rectangle([x_front_face - 3, y_zt - 2, x_spine_coax + 4, y_zt + 2], fill=COLOR_TEXT_GOLD)

    # 7. Side View Dimensions & Callouts (Cleanly stacked inside X: 1200..1470, zero overlaps)
    draw_dim_v(draw, y_cap_top, y_bay4_bot, 1226.0,
               ["390.0 mm", "SPINE", "HEIGHT"],
               ext_x1=x_rear_18 - 4, ext_x2=1220.0, font=FONT_TINY_BOLD)

    draw_dim_h(draw, x_rear_18, x_front_face, y_cap_top - 22.0,
               "18.0 mm HUB/BRKT", ext_y1=y_cap_top - 3, ext_y2=y_cap_top - 27.0,
               font=FONT_TINY_BOLD, text_dx=72.0)

    draw_dim_h(draw, x_rear_spine, x_front_face, y_xo1 - xoh - 14.0,
               "14.0 mm SPINE", ext_y1=y_xo1 - xoh - 2, ext_y2=y_xo1 - xoh - 19.0,
               font=FONT_TINY_BOLD, text_dx=64.0)

    # Callout 1: 7x M3 Captured-Nut Spine Joints
    jy_call = (y_bay1 + bh) - 5.0 * SCALE
    draw_leader_callout(draw, x_front_face + 3, jy_call,
                        x_front_face + 18, jy_call - 12, x_front_face + 135,
                        ["7× M3 SPINE JOINTS",
                         "2× M3×14/16 (14 mm)",
                         "5× M3×20 + M3 NUTS"], font=FONT_TINY_BOLD)

    # Callout 2: Slim 18.0 mm Center Feed Hub
    draw_leader_callout(draw, x_front_face, y_feed_ctr - 14,
                        x_front_face + 22, y_feed_ctr - 34, x_front_face + 145,
                        ["SLIM 18.0 mm FEED HUB",
                         "NO RECESSED POCKET",
                         "UNIFORM M4×20 SCREWS"], font=FONT_TINY_BOLD)

    # Callout 3: Free-Hanging Ø20.5 mm Cone RCA VH101R
    draw_leader_callout(draw, x_cone_ctr + 9.0 * SCALE, (cone_s_top + cone_s_bot) / 2.0,
                        x_cone_ctr + 16, cone_s_top - 4, x_front_face + 150,
                        ["FREE-HANGING CONE",
                         "RCA VH101R (Ø20.5 mm)"], font=FONT_TINY_BOLD)

    # Callout 4: Slack Loop & Lower-Spine Zip-Tie RG6 Strain Relief
    draw_leader_callout(draw, x_spine_coax + 4, y_bay3 - 8.0 * SCALE,
                        x_front_face + 24, y_bay3 + 42, x_front_face + 152,
                        ["RG6 COAX SLACK LOOP",
                         "& 5.0×2.2 mm ZIP-TIE",
                         "SPINE STRAIN RELIEF"], font=FONT_TINY_BOLD)

    # -------------------------------------------------------------------------
    # RIGHT COLUMN: TABLES & TITLE BLOCK (Col 3, X: 1490 to 2162)
    # -------------------------------------------------------------------------
    # 1. CHANNEL MAPPING & RF PERFORMANCE TABLE (Y: 100 to 575)
    p1_box = [1490, 100, 2162, 575]
    draw.rectangle(p1_box, fill=COLOR_PANEL_BG, outline=COLOR_PANEL_BORDER, width=1)
    draw.rectangle([1490, 100, 2162, 130], fill=COLOR_HEADER_BG, outline=COLOR_PANEL_BORDER)
    draw.text((1502, 106), "1. CHANNEL MAPPING & TARGET RF PERFORMANCE (Ch 7–36)", fill=COLOR_TEXT_WHITE, font=FONT_PANEL_HDR)

    tbl1_headers = ["Band / Service", "RF Ch", "Freq Range", "Resonator Bay Element", "Nom Gain", "VSWR", "Polarisation"]
    tbl1_widths = [110, 75, 90, 173, 74, 50, 92]
    tbl1_rows = [
        ["VHF-High TV", "Ch 7–13", "174–216 MHz", "Bay 1 & 4 (674.2 mm VHF)", "~3-4 dBi", "<2.0:1", "Horizontal"],
        ["UHF TV (Low)", "Ch 14–26", "470–542 MHz", "Bay 2 & 3 (361.0 mm UHF)", "~6-8 dBi", "<2.0:1", "Horizontal"],
        ["UHF TV (High)", "Ch 27–36", "542–608 MHz", "Bay 2 & 3 (361.0 mm UHF)", "~6-8 dBi", "<2.0:1", "Horizontal"],
        ["Balanced Feed", "300 Ω Bus", "174–608 MHz", "25 mm THHN Bus & X-Overs", "—", "<1.5:1", "Balanced"],
        ["Coaxial Out", "75 Ω Unbal.", "174–608 MHz", "Free-Hanging VH101R / RG6", "—", "<2.0:1", "Unbalanced"]
    ]
    tbl1_align = ['left', 'center', 'center', 'left', 'center', 'center', 'center']
    tbl1_h = draw_table(draw, 1494, 135, tbl1_widths, tbl1_headers, tbl1_rows,
                        row_height=23, header_height=26, alignments=tbl1_align,
                        font_hdr=FONT_SUBHDR, font_row=FONT_REGULAR)

    # RF Performance Parameters Sub-Box
    rf_sub_y = 135 + tbl1_h + 10
    draw.rectangle([1494, rf_sub_y, 2158, 565], fill=(10, 26, 52), outline=COLOR_PANEL_BORDER)
    draw.rectangle([1494, rf_sub_y, 2158, rf_sub_y + 22], fill=COLOR_HEADER_BG, outline=COLOR_PANEL_BORDER)
    draw.text((1502, rf_sub_y + 3), "ELECTRICAL, MECHANICAL & TOP-PANE WINDOW SPECIFICATIONS", fill=COLOR_TEXT_CYAN, font=FONT_SUBHDR)

    rf_specs = [
        ("Broadband RF Coverage:", "VHF-High (Ch 7–13, 174–216 MHz) & UHF (Ch 14–36, 470–608 MHz)"),
        ("Forward Broadside Gain:", "VHF-High: ~3 to 4 dBi | UHF: ~6 to 8 dBi (0° Horizontal Polarisation)"),
        ("Feedpoint & Balun:", "300:75 Ω Free-Hanging Ø20.5 mm Cone RCA VH101R + Spine Zip-Tie Relief"),
        ("THHN Wire & Saddles:", "3.0 mm OD 12 AWG THHN kept intact; 10–12 mm bare 2.05 mm on 1.5 mm saddles"),
        ("Bay Pitch & Active Span:", "105.0 mm Bay Pitch | 315.0 mm Active 4-Bay Span | 390.0 mm Spine Height"),
        ("Clamps & Spine Joints:", "10× M4×20 Offset Clamps (X=±9.5 mm) | 7× M3 Captured-Nut Spine Joints"),
        ("Top-Pane Window Fit:", "674.2 × 470.0 mm inside 700 × 500 mm Pane (12.9 mm side, 30 mm sash margin)")
    ]
    spec_cur_y = rf_sub_y + 28
    for label, val in rf_specs:
        draw.text((1504, spec_cur_y), label, fill=COLOR_TEXT_WHITE, font=FONT_SMALL_BOLD)
        draw.text((1686, spec_cur_y), val, fill=COLOR_TEXT_CYAN, font=FONT_SMALL)
        spec_cur_y += 18

    # 2. ASSEMBLY, WIRE-BENDING & HARDWARE SPECIFICATIONS (Y: 585 to 1098)
    p2_box = [1490, 585, 2162, 1098]
    draw.rectangle(p2_box, fill=COLOR_PANEL_BG, outline=COLOR_PANEL_BORDER, width=1)
    draw.rectangle([1490, 585, 2162, 615], fill=COLOR_HEADER_BG, outline=COLOR_PANEL_BORDER)
    draw.text((1502, 591), "2. WIRE SCHEDULE, HARDWARE & 34-PART BILL OF MATERIALS (~205 g)", fill=COLOR_TEXT_WHITE, font=FONT_PANEL_HDR)

    # Table 2A: Wire Cutting & Window-Stripping Schedule
    draw.text((1502, 621), "A. 3.0 mm OD 12 AWG THHN WIRE SCHEDULE (~4.9 m TOTAL — INSULATION RETAINED)", fill=COLOR_TEXT_GOLD, font=FONT_SUBHDR)
    tbl2a_headers = ["THHN Element", "Qty", "Cut Len", "Arm & Stripped Windows", "Flare", "True Span"]
    tbl2a_widths = [132, 36, 64, 224, 52, 156]
    tbl2a_rows = [
        ["VHF-High Whiskers", "4", "676 mm", "333 mm/arm + 10–12 mm bare apex", "25.5°", "674.2 mm (147 Tine)"],
        ["UHF Whiskers", "4", "360 mm", "175 mm/arm + 10–12 mm bare apex", "32.5°", "361.0 mm (98 Tine)"],
        ["Spine Phase Lines", "2", "370 mm", "5 × 10–12 mm bare clamp windows", "—", "25.0 mm C-to-C"]
    ]
    tbl2a_align = ['left', 'center', 'right', 'left', 'center', 'center']
    tbl2a_h = draw_table(draw, 1494, 640, tbl2a_widths, tbl2a_headers, tbl2a_rows,
                         row_height=21, header_height=23, alignments=tbl2a_align,
                         font_hdr=FONT_SUBHDR, font_row=FONT_REGULAR)

    # Table 2B: Fasteners & Balun Hardware
    y_2b_lbl = 640 + tbl2a_h + 7
    draw.text((1502, y_2b_lbl), "B. M4/M3 METRIC FASTENERS, FREE-HANGING BALUN & STRAIN RELIEF", fill=COLOR_TEXT_GOLD, font=FONT_SUBHDR)
    tbl2b_headers = ["Hardware Item", "Qty", "Specification", "Application & Mounting Location"]
    tbl2b_widths = [118, 42, 226, 278]
    tbl2b_rows = [
        ["M4 Clamp Sets", "10", "M4×20 Phillips Pan + Ø9 Wshr + Nut", "X=±9.5 mm clamps (8 bay + 2 feed; 7.2 AF)"],
        ["M3 Spine Joints", "2+5", "2× M3×14/16 + 5× M3×20 + 7 Nuts", "7 spine joints (5.7 mm AF rear nut pockets)"],
        ["Matching Balun", "1", "RCA VH101R 300:75Ω (Ø20.5 Cone)", "Free-hanging on +Y M4 Center Feed posts"],
        ["Strain Relief", "2–3", "Nylon Zip-Ties (≤4.8×1.8) + RG6", "Secures RG6 coax to 5.0×2.2 mm spine slots"]
    ]
    tbl2b_align = ['left', 'center', 'left', 'left']
    tbl2b_h = draw_table(draw, 1494, y_2b_lbl + 19, tbl2b_widths, tbl2b_headers, tbl2b_rows,
                         row_height=21, header_height=23, alignments=tbl2b_align,
                         font_hdr=FONT_SUBHDR, font_row=FONT_REGULAR)

    # Table 2C: 3D Printed Structural BOM (34 Production Parts = 198,600 mm³ / ~205 g)
    y_2c_lbl = y_2b_lbl + 19 + tbl2b_h + 7
    draw.text((1502, y_2c_lbl), "C. 34-PART PRINTED BOM: 198,600 mm³ (~205 g SET) + CALIBRATION COUPON", fill=COLOR_TEXT_GOLD, font=FONT_SUBHDR)
    tbl2c_headers = ["Component Name", "STL Deliverable File", "Qty", "Nominal Extents", "Unit Vol"]
    tbl2c_widths = [170, 180, 42, 172, 100]
    tbl2c_rows = [
        ["Center Feed Hub", "BT4V_Center_Feed.stl", "1", "40.0 x 18.0 x 85.0 mm", "24,000 mm³"],
        ["Whisker Bay Bracket", "BT4V_Bay_Bracket.stl", "4", "50.0 x 18.0 x 40.0 mm", "19,000 mm³"],
        ["Modular Spine Segment", "BT4V_Spine_Segment.stl", "2", "30.0 x 14.0 x 85.0 mm", "15,500 mm³"],
        ["Phase Crossover Spacer", "BT4V_Phase_Crossover.stl", "2", "35.0 x 12.0 x 30.0 mm", "6,100 mm³"],
        ["Full-Length Backing Strut", "BT4V_Bowtie_Backing.stl", "24", "164.0 x 12.0 x 8.0 mm", "2,000 mm³"],
        ["Top Hanging Cap", "BT4V_Hanging_Cap.stl", "1", "44.0 x 18.0 x 30.0 mm", "7,400 mm³"],
        ["Fit Calibration Coupon*", "BT4V_Fit_Coupon.stl", "1*", "90.0 x 50.0 x 10.0 mm", "26,500 mm³"]
    ]
    tbl2c_align = ['left', 'left', 'center', 'center', 'right']
    draw_table(draw, 1494, y_2c_lbl + 19, tbl2c_widths, tbl2c_headers, tbl2c_rows,
               row_height=20, header_height=22, alignments=tbl2c_align,
               font_hdr=FONT_SUBHDR, font_row=FONT_REGULAR)

    # 3. FORMAL ENGINEERING TITLE BLOCK (Y: 1105 to 1462)
    p3_box = [1490, 1105, 2162, 1462]
    draw.rectangle(p3_box, fill=(8, 22, 45), outline=COLOR_FRAME_OUTER, width=2)

    # Top cell: Main Title (Exact string per Requirements.md §12.1)
    draw.rectangle([1490, 1105, 2162, 1165], fill=(14, 38, 76), outline=COLOR_PANEL_BORDER, width=1)
    draw.text((1504, 1113), "BT4-V 3D PRINTED ANTENNA — 4-BAY BOWTIE + VHF (v0.4.0)", fill=COLOR_TEXT_WHITE, font=FONT_PANEL_HDR)
    draw.text((1504, 1138), "COMPACT 700×500 mm TOP-PANE WINDOW ARRAY • 3.0 mm THHN • M4/M3 HARDWARE", fill=COLOR_TEXT_CYAN, font=FONT_REGULAR)

    # Grid partitions for Title Block
    draw.line([(1700, 1165), (1700, 1410)], fill=COLOR_PANEL_BORDER, width=1)
    draw.line([(1910, 1165), (1910, 1410)], fill=COLOR_PANEL_BORDER, width=1)

    # Col A:
    draw.text((1502, 1175), "DRAWING NUMBER:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1502, 1190), "DWG-BT4V-001", fill=COLOR_TEXT_WHITE, font=FONT_BOLD)

    draw.text((1502, 1215), "REVISION:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1502, 1230), "v0.4.0 (PRODUCTION BASELINE)", fill=COLOR_TEXT_GOLD, font=FONT_BOLD)

    draw.text((1502, 1255), "SYSTEM SHEET:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1502, 1270), "SHEET 1 OF 1 (COMPLETE)", fill=COLOR_TEXT_WHITE, font=FONT_BOLD)

    draw.text((1502, 1295), "CANVAS RESOLUTION:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1502, 1310), "2200 x 1500 PIXELS", fill=COLOR_TEXT_CYAN, font=FONT_MONO_BOLD)

    draw.text((1502, 1335), "PRODUCTION SET MASS:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1502, 1350), "34 PCS • 198,600 mm³ (~205 g)", fill=COLOR_TEXT_WHITE, font=FONT_SMALL_BOLD)

    draw.text((1502, 1375), "CAD ENVIRONMENT:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1502, 1390), "FreeCAD Part API / Python 3", fill=COLOR_TEXT_CYAN, font=FONT_SMALL)

    # Col B:
    draw.text((1712, 1175), "DRAWING SCALE:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1712, 1190), "1:1.3 (ELEVATION VIEWS)", fill=COLOR_TEXT_WHITE, font=FONT_BOLD)

    draw.text((1712, 1215), "LINEAR UNITS / ANGLES:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1712, 1230), "MILLIMETERS [mm] / DEGREES [°]", fill=COLOR_TEXT_WHITE, font=FONT_SMALL_BOLD)

    draw.text((1712, 1255), "ORTHOGRAPHIC PROJECTION:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1712, 1270), "THIRD ANGLE PROJECTION", fill=COLOR_TEXT_WHITE, font=FONT_SMALL_BOLD)

    # Standard Third-Angle Projection Symbol
    sym_y = 1320
    draw.ellipse([1740 - 10, sym_y - 10, 1740 + 10, sym_y + 10], outline=COLOR_TEXT_CYAN, width=1)
    draw.ellipse([1740 - 5, sym_y - 5, 1740 + 5, sym_y + 5], outline=COLOR_TEXT_CYAN, width=1)
    draw.line([(1725, sym_y), (1755, sym_y)], fill=COLOR_CENTERLINE, width=1)
    draw.line([(1740, sym_y - 15), (1740, sym_y + 15)], fill=COLOR_CENTERLINE, width=1)

    draw.polygon([
        (1770, sym_y - 10),
        (1795, sym_y - 5),
        (1795, sym_y + 5),
        (1770, sym_y + 10)
    ], outline=COLOR_TEXT_CYAN, width=1)
    draw.line([(1760, sym_y), (1805, sym_y)], fill=COLOR_CENTERLINE, width=1)

    draw.text((1712, 1365), "PRINT BED / PROFILE:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1712, 1380), "180×180+ mm | 0.20 mm / 30% Gyroid", fill=COLOR_TEXT_WHITE, font=FONT_SMALL)

    # Col C:
    draw.text((1922, 1175), "AUTHOR / DESIGN TEAM:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1922, 1190), "OpenCode BT4-V Engineering", fill=COLOR_TEXT_WHITE, font=FONT_BOLD)

    draw.text((1922, 1215), "RELEASE DATE:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1922, 1230), "2026-11-28", fill=COLOR_TEXT_WHITE, font=FONT_BOLD)

    draw.text((1922, 1255), "TARGET MATERIAL:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1922, 1270), "PETG / 12 AWG THHN (3.0 mm OD)", fill=COLOR_TEXT_GOLD, font=FONT_BOLD)

    draw.text((1922, 1295), "MANUFACTURING TOLERANCES:", fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
    draw.text((1922, 1310), "3D Print: ±0.1 mm | Solid Vol: ±2%", fill=COLOR_TEXT_CYAN, font=FONT_SMALL)
    draw.text((1922, 1324), "Wire Cut: ±1.0 mm | Flare: ±0.5°", fill=COLOR_TEXT_CYAN, font=FONT_SMALL)

    # Status approval badge
    draw.rectangle([1922, 1350, 2150, 1395], fill=(16, 48, 28), outline=COLOR_TEXT_GREEN, width=1)
    draw.text((1935, 1358), "STATUS: VERIFIED & APPROVED", fill=COLOR_TEXT_GREEN, font=FONT_BOLD)
    draw.text((1935, 1374), "PASSED v0.4.0 CAD CHECKS", fill=COLOR_TEXT_WHITE, font=FONT_SMALL)

    # Bottom Copyright & Notice Bar
    draw.rectangle([1490, 1410, 2162, 1462], fill=(10, 26, 52), outline=COLOR_PANEL_BORDER, width=1)
    draw.text((1504, 1422), "NOTICE: SPECIFICATIONS ARE AUTHORITATIVE PER REQUIREMENTS.MD v0.4.0 (§3–§16).", fill=COLOR_TEXT_MUTED, font=FONT_TINY)
    draw.text((1504, 1438), "PROPRIETARY — COPYRIGHT (C) 2026 ZERO4281. ALL RIGHTS RESERVED.", fill=COLOR_TEXT_MUTED, font=FONT_TINY)

    # -------------------------------------------------------------------------
    # BOTTOM STRIP: GENERAL FABRICATION NOTES (X: 42 to 1475, Y: 1245 to 1462)
    # -------------------------------------------------------------------------
    draw.rectangle([42, 1245, 1475, 1275], fill=COLOR_HEADER_BG, outline=COLOR_PANEL_BORDER)
    draw.text((54, 1251), "GENERAL ENGINEERING, THHN WINDOW-STRIPPING & TOP-PANE INSTALLATION NOTES", fill=COLOR_TEXT_WHITE, font=FONT_PANEL_HDR)

    # 3 Structured Instruction Columns
    draw.line([(512, 1275), (512, 1462)], fill=COLOR_PANEL_BORDER, width=1)
    draw.line([(995, 1275), (995, 1462)], fill=COLOR_PANEL_BORDER, width=1)

    # Column 1 Notes
    draw.text((54, 1282), "1. 180×180+ mm FDM PRINTING & M3 SPINE", fill=COLOR_TEXT_GOLD, font=FONT_SUBHDR)
    col1_notes = [
        "• Bed Compatibility: Longest part is 164.0 mm (BT4V_Bowtie_Backing.stl),",
        "  printing flat with 0 supports on 180×180, 220×220, and 235×235 mm beds.",
        "• Profile: PETG (UV/window heat) or PLA; 0.4 mm nozzle, 0.20 mm layers,",
        "  3 perimeters, 30% gyroid/grid infill (~205 g, 198,600 mm³ 34-pc set).",
        "• Fit Coupon: Print BT4V_Fit_Coupon.stl first to verify 3.0 mm THHN C-clip,",
        "  1.5 mm copper saddle, X=±9.5 mm M4 posts, and M3 joint tolerances.",
        "• Modular Spine: Lock all 7 joints with 2× M3×14/16 mm (Spine Segs) +",
        "  5× M3×20 mm screws & 7× captured M3 hex nuts (105.0 mm bay pitch)."
    ]
    ny = 1301
    for line in col1_notes:
        draw.text((54, ny), line, fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
        ny += 18

    # Column 2 Notes
    draw.text((524, 1282), "2. 3.0 mm THHN WINDOW STRIPPING & STRUTS", fill=COLOR_TEXT_GOLD, font=FONT_SUBHDR)
    col2_notes = [
        "• Keep THHN Jacket ON: Use 3.0 mm OD 12 AWG THHN (~4.9 m total: 4×676 mm",
        "  VHF, 4×360 mm UHF, 2×370 mm phase). Do NOT full-strip insulation.",
        "• Contact Windows: Strip 10–12 mm bare copper (2.05 mm) ONLY at the 8",
        "  whisker apexes & 10 phase clamp stations (Z = ±157.5, ±52.5, 0.0 mm).",
        "• Offset Clamping: Seat bare windows on stepped 1.5 mm saddles (+0.55 mm",
        "  proud) under 10× M4×20 mm screws + Ø9 mm washers at X = ±9.5 mm.",
        "• Backing Struts: Bend VHF to 25.5° & UHF to 32.5°; snap 1× 164 mm strut",
        "  per UHF arm (8) & 2 daisy-chained 164 mm struts per VHF arm (16)."
    ]
    ny = 1301
    for line in col2_notes:
        draw.text((524, ny), line, fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
        ny += 18

    # Column 3 Notes
    draw.text((1007, 1282), "3. FREE-HANGING BALUN & TOP-PANE MOUNT", fill=COLOR_TEXT_GOLD, font=FONT_SUBHDR)
    col3_notes = [
        "• Free-Hanging Balun: Clamp RCA VH101R (Ø20.5 mm tapered cone) fork lugs",
        "  under front M4×20 mm Center Feed posts; let cone hang freely on +Y.",
        "• Coax Strain Relief: Form a small RG6 slack loop from the F-connector",
        "  and zip-tie RG6 coax to lower-spine 5.0×2.2 mm strain-relief slots.",
        "• Top-Pane Fit: Hang inside a 700×500 mm (70×50 cm) upper window pane",
        "  via dual Ø5.0 mm eyelets (Cap tucked 32.5 mm below Bay 1 VHF tips).",
        "• Sash & Screen Clearance: 674.2×470.0 mm envelope leaves 12.9 mm side",
        "  margin, 30.0 mm above 500 mm sash lock, and clears lower insect screen."
    ]
    ny = 1301
    for line in col3_notes:
        draw.text((1007, ny), line, fill=COLOR_TEXT_MUTED, font=FONT_SMALL)
        ny += 18

    # -------------------------------------------------------------------------
    # EXPORT & VERIFICATION
    # -------------------------------------------------------------------------
    print(f"[bt4v_drawing] Saving 2D technical drawing to: {output_path}")
    out_dir = os.path.dirname(output_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    img.save(output_path, "PNG", optimize=True)

    if not os.path.exists(output_path):
        raise FileNotFoundError(f"Export failed: {output_path} does not exist.")

    file_size = os.path.getsize(output_path)
    with Image.open(output_path) as chk_img:
        dims = chk_img.size

    print(f"[bt4v_drawing] Verification Results:")
    print(f"  - File: {output_path}")
    print(f"  - Dimensions: {dims[0]} x {dims[1]} px (Expected: {CANVAS_WIDTH} x {CANVAS_HEIGHT})")
    print(f"  - File Size: {file_size:,} bytes ({file_size / 1024:.1f} kB)")

    if dims != (CANVAS_WIDTH, CANVAS_HEIGHT):
        raise ValueError(f"Image dimension mismatch: got {dims}, expected ({CANVAS_WIDTH}, {CANVAS_HEIGHT})")

    if file_size <= MIN_FILE_SIZE_BYTES:
        raise ValueError(f"Image file size too small: {file_size} bytes (must exceed {MIN_FILE_SIZE_BYTES} bytes)")

    print("[bt4v_drawing] 2D technical drawing generation complete: SUCCESS (Exit 0)")
    return True


# -----------------------------------------------------------------------------
# CLI ARGUMENT PARSER (Plan.md §4 Exit Code Contract)
# -----------------------------------------------------------------------------
def parse_args(argv=None) -> str:
    """Parse CLI arguments; return output PNG path or exit 0 (--help) / 2 (invalid CLI args)."""
    if argv is None:
        argv = sys.argv[1:]

    positional = []
    for arg in argv:
        if arg in ("-h", "--help"):
            print((__doc__ or "").strip(), flush=True)
            sys.exit(0)
        if arg.startswith("-"):
            print(f"[bt4v_drawing] ERROR: Unrecognized CLI flag: {arg}", file=sys.stderr, flush=True)
            sys.exit(2)
        positional.append(arg)

    if len(positional) > 1:
        print(
            f"[bt4v_drawing] ERROR: Expected at most 1 positional output_path argument, got {len(positional)}: {positional}",
            file=sys.stderr,
            flush=True,
        )
        sys.exit(2)

    if len(positional) == 1:
        if not positional[0].strip():
            print("[bt4v_drawing] ERROR: Output path argument must not be empty.", file=sys.stderr, flush=True)
            sys.exit(2)
        return positional[0]

    default_out = os.environ.get("OUT_PATH", OUTPUT_PATH)
    if not default_out or not default_out.strip():
        print("[bt4v_drawing] ERROR: Output path must not be empty.", file=sys.stderr, flush=True)
        sys.exit(2)
    return default_out


if __name__ == "__main__":
    out_target = parse_args(sys.argv[1:])
    try:
        success = generate_drawing(out_target)
        sys.exit(0 if success else 1)
    except Exception as exc:
        print(f"[bt4v_drawing] ERROR: {exc}", file=sys.stderr, flush=True)
        import traceback
        traceback.print_exc()
        sys.exit(1)
