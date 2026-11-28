#!/usr/bin/env python3
"""
BT4-V 3D Printed Antenna — 3D Printable Parts Preview Generator (v0.4.0)

Generates the master 3D printable parts preview deliverable:
    'BT4-V Parts Preview.png' (1800 × 800 px) in the project root directory.

Technical Specifications & Requirements Baseline:
- Requirements Baseline: Requirements.md §5–§11, §12.2, §15, §16.3 (v0.4.0)
- Deliverable: Exactly 1800 x 800 px PNG image, >10 kB file size.
- Theme: High-contrast, clean modern rendering theme:
  Dark charcoal (#161B22) background, card containers (#21262D),
  crisp line art, shaded isometric 3D views for all 7 printable v0.4.0 STL
  parts + 8-piece / 7-joint M3 Modular Spine Assembly (~205 g, 198,600 mm³).

Usage:
    python3 python/bt4v_preview.py [-h | --help] [output_path]
"""

import math
import os
import sys
from PIL import Image, ImageDraw, ImageFont

# -----------------------------------------------------------------------------
# DIRECTORY SELF-RESOLUTION & CONSTANTS
# -----------------------------------------------------------------------------
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR) if os.path.basename(SCRIPT_DIR) == "python" else SCRIPT_DIR
OUTPUT_FILENAME = "BT4-V Parts Preview.png"
OUTPUT_PATH = os.path.join(PROJECT_ROOT, OUTPUT_FILENAME)

CANVAS_WIDTH = 1800
CANVAS_HEIGHT = 800
MIN_FILE_SIZE_BYTES = 10 * 1024  # >10 kB per Testing Strategy §2.2

# -----------------------------------------------------------------------------
# COLOR PALETTE (Clean Modern Dark Charcoal Theme)
# -----------------------------------------------------------------------------
COLOR_CANVAS_BG = (22, 27, 34)       # Dark charcoal #161B22
COLOR_BANNER_BG = (13, 17, 23)       # Dark header/footer banner #0D1117
COLOR_CARD_BG = (33, 38, 45)         # Card container #21262D
COLOR_CARD_BORDER = (48, 54, 61)     # Card border #30363D
COLOR_CARD_HDR = (26, 32, 40)        # Card header #1A2028
COLOR_CARD_STRIP = (20, 25, 31)      # Sub-header strip

# Text & Badges
COLOR_TEXT_WHITE = (240, 246, 252)   # Primary text #F0F6FC
COLOR_TEXT_CYAN = (121, 192, 255)    # Accent cyan #79C0FF
COLOR_TEXT_BLUE = (88, 166, 255)     # Primary blue #58A6FF
COLOR_TEXT_GOLD = (227, 179, 65)     # Highlight gold #E3B341
COLOR_TEXT_GREEN = (63, 185, 80)     # Verified green #3FB950
COLOR_TEXT_PURPLE = (188, 140, 255)  # Purple accent #BC8CFF
COLOR_TEXT_MUTED = (139, 148, 158)   # Secondary text #8B949E

# 3D Shading & Functional Colors
COLOR_PLASTIC_BASE = (48, 102, 170)  # Mid tone blue #3066AA
COLOR_PLASTIC_ACCENT = (58, 118, 192)# Lighter accent
COLOR_PLASTIC_EDGE = (120, 195, 255) # Crisp cyan edge outline #78C3FF
COLOR_CAVITY_FILL = (18, 30, 48)     # Dark recessed cavity
COLOR_CAVITY_EDGE = (70, 130, 200)   # Cavity rim outline
COLOR_THHN = (218, 122, 38)          # 3.0 mm OD 12 AWG THHN wire jacket
COLOR_COPPER = (255, 178, 92)        # Stripped 2.05 mm bare copper window
COLOR_COPPER_EDGE = (255, 210, 150)  # Copper highlight
COLOR_STEEL = (225, 235, 245)        # M4 & M3 hardware
COLOR_BALUN_BODY = (32, 46, 62)      # Free-hanging RCA VH101R cone body
COLOR_BALUN_ACCENT = (240, 145, 70)  # RCA cone accent


# -----------------------------------------------------------------------------
# FONT LOADER WITH COMPREHENSIVE FALLBACKS
# -----------------------------------------------------------------------------
def load_font(size: int, bold: bool = False, mono: bool = False) -> ImageFont.ImageFont:
    """Loads best available TrueType font on Linux systems with graceful fallback."""
    if mono:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
            "/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf" if bold else
            "/usr/share/fonts/truetype/freefont/FreeMono.ttf",
        ]
    else:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf" if bold else
            "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
        ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


# Fonts
FONT_TITLE = load_font(17, bold=True)
FONT_SUBTITLE = load_font(10, bold=False)
FONT_BADGE = load_font(9, bold=True)
FONT_CARD_TITLE = load_font(11, bold=True)
FONT_CARD_METRIC = load_font(9, bold=True, mono=True)
FONT_LOC_LABEL = load_font(8, bold=True)
FONT_LOC_VALUE = load_font(8, bold=False)
FONT_CALLOUT = load_font(8, bold=True)
FONT_CALLOUT_SUB = load_font(7, bold=False)
FONT_FOOTER_HDR = load_font(8, bold=True)
FONT_FOOTER_TXT = load_font(8, bold=False)
FONT_BANNER_HDR = load_font(9, bold=True)
FONT_BANNER_TXT = load_font(8, bold=False)


# -----------------------------------------------------------------------------
# 3D ISOMETRIC / ORTHOGRAPHIC CAMERA & LIGHTING ENGINE
# -----------------------------------------------------------------------------
class Camera:
    """Orthographic 3D look-at camera with Lambertian directional lighting."""
    def __init__(self, eye=(85.0, -110.0, 75.0), target=(0.0, 0.0, 0.0)):
        fx = target[0] - eye[0]
        fy = target[1] - eye[1]
        fz = target[2] - eye[2]
        flen = math.sqrt(fx * fx + fy * fy + fz * fz)
        self.fx, self.fy, self.fz = fx / flen, fy / flen, fz / flen

        # Camera Right = normalize(Forward x WorldUp(0,0,1))
        rx = self.fy * 1.0
        ry = -self.fx * 1.0
        rz = 0.0
        rlen = math.sqrt(rx * rx + ry * ry)
        self.rx, self.ry, self.rz = rx / rlen, ry / rlen, rz / rlen

        # Camera Up = Camera Right x Forward
        self.ux = self.ry * self.fz - self.rz * self.fy
        self.uy = self.rz * self.fx - self.rx * self.fz
        self.uz = self.rx * self.fy - self.ry * self.fx
        self.target = target

    def project(self, x: float, y: float, z: float, cx: float, cy: float, scale: float):
        vx = x - self.target[0]
        vy = y - self.target[1]
        vz = z - self.target[2]
        u = cx + scale * (vx * self.rx + vy * self.ry + vz * self.rz)
        v = cy - scale * (vx * self.ux + vy * self.uy + vz * self.uz)
        depth = vx * self.fx + vy * self.fy + vz * self.fz
        return u, v, depth


class Mesh3D:
    """3D polygon mesh container supporting depth-sorted shaded rendering."""
    def __init__(self):
        self.faces = []

    def add_face(self, pts, normal, base_col, edge_col=COLOR_PLASTIC_EDGE, lw=1, bias=0.0):
        self.faces.append((pts, normal, base_col, edge_col, lw, bias))

    def add_box(self, x0, y0, z0, dx, dy, dz, base_col=COLOR_PLASTIC_BASE, edge_col=COLOR_PLASTIC_EDGE, lw=1, bias=0.0):
        x1, y1, z1 = x0 + dx, y0 + dy, z0 + dz
        self.add_face([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], (0, 0, 1), base_col, edge_col, lw, bias)
        self.add_face([(x0, y0, z0), (x0, y1, z0), (x1, y1, z0), (x1, y0, z0)], (0, 0, -1), base_col, edge_col, lw, bias)
        self.add_face([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], (0, -1, 0), base_col, edge_col, lw, bias)
        self.add_face([(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)], (0, 1, 0), base_col, edge_col, lw, bias)
        self.add_face([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], (1, 0, 0), base_col, edge_col, lw, bias)
        self.add_face([(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], (-1, 0, 0), base_col, edge_col, lw, bias)

    def add_cavity(self, x0, y0, z0, dx, dy, dz, cav_col=COLOR_CAVITY_FILL, edge_col=COLOR_CAVITY_EDGE, lw=1, bias=-6.0):
        x1, y1, z1 = x0 + dx, y0 + dy, z0 + dz
        self.add_face([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], (0, -1, 0), cav_col, edge_col, lw, bias)
        self.add_face([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], (0, 0, 1), cav_col, edge_col, lw, bias)
        self.add_face([(x0, y0, z1), (x0, y1, z1), (x1, y1, z1), (x1, y0, z1)], (0, 0, -1), cav_col, edge_col, lw, bias)
        self.add_face([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], (1, 0, 0), cav_col, edge_col, lw, bias)
        self.add_face([(x1, y1, z0), (x1, y0, z0), (x1, y0, z1), (x1, y1, z1)], (-1, 0, 0), cav_col, edge_col, lw, bias)

    def add_cylinder_z(self, cx, cy, z0, z1, radius, sides=12, base_col=COLOR_STEEL, edge_col=COLOR_PLASTIC_EDGE, bias=0.0):
        pts_bot = []
        pts_top = []
        for i in range(sides):
            th = 2.0 * math.pi * i / sides
            px = cx + radius * math.cos(th)
            py = cy + radius * math.sin(th)
            pts_bot.append((px, py, z0))
            pts_top.append((px, py, z1))
        self.add_face(pts_top, (0, 0, 1), base_col, edge_col, 1, bias)
        for i in range(sides):
            j = (i + 1) % sides
            th_mid = 2.0 * math.pi * (i + 0.5) / sides
            nx = math.cos(th_mid)
            ny = math.sin(th_mid)
            quad = [pts_bot[i], pts_bot[j], pts_top[j], pts_top[i]]
            self.add_face(quad, (nx, ny, 0), base_col, edge_col, 1, bias)

    def add_frustum_z(self, cx, cy, z0, z1, r_bot, r_top, sides=12, base_col=COLOR_BALUN_BODY, edge_col=COLOR_BALUN_ACCENT, bias=0.0):
        """Adds a tapered vertical cone/frustum (used for the Ø20.5 mm cone-shaped RCA VH101R)."""
        pts_bot = []
        pts_top = []
        for i in range(sides):
            th = 2.0 * math.pi * i / sides
            pts_bot.append((cx + r_bot * math.cos(th), cy + r_bot * math.sin(th), z0))
            pts_top.append((cx + r_top * math.cos(th), cy + r_top * math.sin(th), z1))
        self.add_face(pts_top, (0, 0, 1), base_col, edge_col, 1, bias)
        for i in range(sides):
            j = (i + 1) % sides
            th_mid = 2.0 * math.pi * (i + 0.5) / sides
            nx = math.cos(th_mid)
            ny = math.sin(th_mid)
            quad = [pts_bot[i], pts_bot[j], pts_top[j], pts_top[i]]
            self.add_face(quad, (nx, ny, 0.2), base_col, edge_col, 1, bias)

    def add_cylinder_y(self, cx, y0, y1, cz, radius, sides=12, base_col=COLOR_STEEL, edge_col=COLOR_PLASTIC_EDGE, bias=0.0):
        pts_front = []
        pts_back = []
        for i in range(sides):
            th = 2.0 * math.pi * i / sides
            px = cx + radius * math.cos(th)
            pz = cz + radius * math.sin(th)
            pts_front.append((px, y0, pz))
            pts_back.append((px, y1, pz))
        self.add_face(pts_front, (0, -1, 0), base_col, edge_col, 1, bias)
        for i in range(sides):
            j = (i + 1) % sides
            th_mid = 2.0 * math.pi * (i + 0.5) / sides
            nx = math.cos(th_mid)
            nz = math.sin(th_mid)
            quad = [pts_front[i], pts_front[j], pts_back[j], pts_back[i]]
            self.add_face(quad, (nx, 0, nz), base_col, edge_col, 1, bias)

    def render(self, draw: ImageDraw.ImageDraw, camera: Camera, cx: float, cy: float, scale: float,
               light_dir=(-0.4, -0.65, 0.65)):
        lx, ly, lz = light_dir
        llen = math.sqrt(lx * lx + ly * ly + lz * lz)
        lx, ly, lz = lx / llen, ly / llen, lz / llen

        rendered = []
        for pts, (nx, ny, nz), base_col, edge_col, lw, bias in self.faces:
            dot_cam = -(nx * camera.fx + ny * camera.fy + nz * camera.fz)
            if dot_cam > 0.001:
                poly2d = []
                d_sum = 0.0
                for px, py, pz in pts:
                    u, v, d = camera.project(px, py, pz, cx, cy, scale)
                    poly2d.append((u, v))
                    d_sum += d
                avg_depth = (d_sum / len(pts)) + bias
                dot_l = nx * lx + ny * ly + nz * lz
                bright = 0.36 + 0.64 * max(0.0, dot_l)
                col = (
                    min(255, max(0, int(base_col[0] * bright))),
                    min(255, max(0, int(base_col[1] * bright))),
                    min(255, max(0, int(base_col[2] * bright)))
                )
                rendered.append((avg_depth, poly2d, col, edge_col, lw))

        rendered.sort(key=lambda item: item[0], reverse=True)
        for _, poly, col, edge_col, lw in rendered:
            draw.polygon(poly, fill=col, outline=edge_col)


# -----------------------------------------------------------------------------
# 3D MODEL BUILDERS FOR THE 8 PANELS (7 v0.4.0 STL PARTS + 1 SPINE ASSEMBLY)
# -----------------------------------------------------------------------------
def build_center_feed_hub() -> Mesh3D:
    """1. Slim Center Feed Hub: 40 × 18 × 85 mm (24,000 mm³), no recessed pocket, free-hanging cone VH101R."""
    m = Mesh3D()
    # Slim 18.0 mm Y body (75.0 mm active Z: -37.5..+37.5) + central 40 mm M4 boss (NO recessed balun pocket!)
    m.add_box(-15, -9, -37.5, 30, 18, 75, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    m.add_box(-20, -9, -18.0, 40, 18, 36, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    # +Z 12 x 8 x 10 mm spine tenon & Ø3.3 mm M3 hole (Z = +42.5)
    m.add_box(-6, -4, 37.5, 12, 8, 10, COLOR_PLASTIC_ACCENT, (140, 210, 255))
    m.add_cylinder_y(0, -4.5, -3.5, 42.5, 1.65, sides=8, base_col=COLOR_CAVITY_FILL, edge_col=COLOR_PLASTIC_EDGE)
    # -Z mortise Ø3.3 mm M3 hole (Z = -32.5)
    m.add_cylinder_y(0, -9.4, -8.5, -32.5, 1.65, sides=8, base_col=COLOR_CAVITY_FILL, edge_col=COLOR_PLASTIC_EDGE, bias=-5.0)
    # 25.0 mm pitch (X = ±12.5) 3.0 mm THHN phase wires + 10 mm stripped 2.05 mm bare-copper windows on 1.5 mm saddles
    m.add_box(-14.0, -9.6, -37.5, 3.0, 1.4, 75.0, COLOR_THHN, COLOR_COPPER_EDGE, bias=-4.0)
    m.add_box(11.0, -9.6, -37.5, 3.0, 1.4, 75.0, COLOR_THHN, COLOR_COPPER_EDGE, bias=-4.0)
    m.add_box(-13.6, -10.1, -5.5, 2.2, 1.5, 11.0, COLOR_COPPER, COLOR_TEXT_WHITE, bias=-6.0)
    m.add_box(11.4, -10.1, -5.5, 2.2, 1.5, 11.0, COLOR_COPPER, COLOR_TEXT_WHITE, bias=-6.0)
    # Tangent-offset X = ±9.5 mm (19.0 mm pitch) M4 × 20 mm screws + Ø9 mm washers at Z = 0
    m.add_cylinder_y(-9.5, -11.2, -9.0, 0.0, 4.2, sides=12, base_col=COLOR_STEEL, edge_col=COLOR_TEXT_WHITE, bias=-9.0)
    m.add_cylinder_y(9.5, -11.2, -9.0, 0.0, 4.2, sides=12, base_col=COLOR_STEEL, edge_col=COLOR_TEXT_WHITE, bias=-9.0)
    # Lower-spine 5.0 × 2.2 mm zip-tie strain-relief slot (Z = -21.5)
    m.add_cavity(-2.5, -9.2, -22.6, 5.0, 3.0, 2.2, COLOR_CAVITY_FILL, (90, 160, 230), bias=-7.0)
    # Free-hanging Ø20.5 mm tapered cone RCA VH101R suspended in front (+Y -> camera -Y) from M4 posts
    m.add_box(-8.5, -17.0, -7.0, 2.0, 6.0, 7.0, COLOR_STEEL, COLOR_BALUN_ACCENT, bias=-11.0)
    m.add_box(6.5, -17.0, -7.0, 2.0, 6.0, 7.0, COLOR_STEEL, COLOR_BALUN_ACCENT, bias=-11.0)
    m.add_frustum_z(0.0, -19.5, -27.0, -7.0, r_bot=10.25, r_top=6.2, sides=12,
                    base_col=COLOR_BALUN_BODY, edge_col=COLOR_BALUN_ACCENT, bias=-14.0)
    m.add_cylinder_z(0.0, -19.5, -33.0, -27.0, 3.6, sides=10, base_col=COLOR_STEEL, edge_col=COLOR_TEXT_WHITE, bias=-15.0)
    return m


def build_whisker_bay_bracket() -> Mesh3D:
    """2. Whisker Bay Bracket: 50 × 18 × 40 mm (19,000 mm³), X=±9.5 M4 clamps, 1.5 mm saddles, zip-tie slot."""
    m = Mesh3D()
    m.add_box(-13, -9, -15, 26, 18, 30, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    m.add_box(-25, -9, -12, 12, 18, 24, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    m.add_box(13, -9, -12, 12, 18, 24, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    # +Z 12 x 8 x 10 mm tenon + Ø3.3 mm M3 hole (Z = +20) & -Z mortise + Ø3.3 mm M3 hole (Z = -10)
    m.add_box(-6, -4, 15, 12, 8, 10, COLOR_PLASTIC_ACCENT, (140, 210, 255))
    m.add_cylinder_y(0, -4.5, -3.5, 20, 1.65, sides=8, base_col=COLOR_CAVITY_FILL, edge_col=COLOR_PLASTIC_EDGE)
    m.add_cylinder_y(0, -9.4, -8.5, -10, 1.65, sides=8, base_col=COLOR_CAVITY_FILL, edge_col=COLOR_PLASTIC_EDGE, bias=-5.0)
    # 4 lateral 4.2 x 6.2 x 4.2 mm backing-strut wing sockets (X = ±25)
    for sz in [-5.5, 5.5]:
        m.add_cavity(-25.1, -3.1, sz - 2.1, 4.2, 6.2, 4.2, COLOR_CAVITY_FILL, COLOR_CAVITY_EDGE, bias=-6.0)
        m.add_cavity(20.9, -3.1, sz - 2.1, 4.2, 6.2, 4.2, COLOR_CAVITY_FILL, COLOR_CAVITY_EDGE, bias=-6.0)
    # Straight 25.0 mm THHN phase grooves + 10 mm stripped 2.05 mm bare-copper windows on 1.5 mm saddles
    m.add_box(-14.0, -9.5, -15, 3.0, 1.3, 30, COLOR_THHN, COLOR_COPPER_EDGE, bias=-5.0)
    m.add_box(11.0, -9.5, -15, 3.0, 1.3, 30, COLOR_THHN, COLOR_COPPER_EDGE, bias=-5.0)
    m.add_box(-13.6, -10.0, -5.0, 2.2, 1.4, 10.0, COLOR_COPPER, COLOR_TEXT_WHITE, bias=-6.0)
    m.add_box(11.4, -10.0, -5.0, 2.2, 1.4, 10.0, COLOR_COPPER, COLOR_TEXT_WHITE, bias=-6.0)
    # Angled THHN whisker arms exiting lateral wings
    for sz in [5.5, -5.5]:
        m.add_box(-28, -9.6, sz - 1.3, 14, 1.4, 2.6, COLOR_THHN, COLOR_COPPER_EDGE, bias=-7.0)
        m.add_box(14, -9.6, sz - 1.3, 14, 1.4, 2.6, COLOR_THHN, COLOR_COPPER_EDGE, bias=-7.0)
    # Offset X = ±9.5 mm (19.0 mm pitch) M4 × 20 mm screws + Ø9 mm washers at Z = 0
    m.add_cylinder_y(-9.5, -11.0, -9.0, 0, 4.0, sides=12, base_col=COLOR_STEEL, edge_col=COLOR_TEXT_WHITE, bias=-11.0)
    m.add_cylinder_y(9.5, -11.0, -9.0, 0, 4.0, sides=12, base_col=COLOR_STEEL, edge_col=COLOR_TEXT_WHITE, bias=-11.0)
    # Central 5.0 x 2.2 mm zip-tie strain-relief slot at X = 0, Z = +8
    m.add_cavity(-2.5, -9.2, 6.9, 5.0, 3.0, 2.2, COLOR_CAVITY_FILL, (90, 160, 230), bias=-8.0)
    return m


def build_spine_segment() -> Mesh3D:
    """3. Spine Segment: 30 × 14 × 85 mm (15,500 mm³), 75 mm active, 20×30 crossover waist, M3 + 5.7×2.2 nut."""
    m = Mesh3D()
    # Upper & lower 30 mm wide sections (Z: 15..37.5 & -37.5..-15) + central 20 x 30 mm crossover waist (Z: -15..+15)
    m.add_box(-15, -7, 15.0, 30, 14, 22.5, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    m.add_box(-10, -7, -15.0, 20, 14, 30.0, COLOR_PLASTIC_ACCENT, COLOR_PLASTIC_EDGE)
    m.add_box(-15, -7, -37.5, 30, 14, 22.5, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    # I-beam web pockets above & below waist
    m.add_cavity(-7.5, -7.1, 18.0, 15.0, 3.5, 14.0, COLOR_CAVITY_FILL, COLOR_CAVITY_EDGE, bias=-4.0)
    m.add_cavity(-7.5, -7.1, -30.0, 15.0, 3.5, 12.0, COLOR_CAVITY_FILL, COLOR_CAVITY_EDGE, bias=-4.0)
    # +Z 12 x 8 x 10 mm tenon + Ø3.3 mm M3 hole (Z = +42.5) & -Z mortise Ø3.3 mm M3 hole (Z = -32.5)
    m.add_box(-6, -4, 37.5, 12, 8, 10.0, COLOR_PLASTIC_ACCENT, (140, 210, 255))
    m.add_cylinder_y(0, -4.5, -3.5, 42.5, 1.65, sides=8, base_col=COLOR_CAVITY_FILL, edge_col=COLOR_PLASTIC_EDGE)
    m.add_cylinder_y(0, -7.4, -6.5, -32.5, 1.65, sides=8, base_col=COLOR_CAVITY_FILL, edge_col=COLOR_PLASTIC_EDGE, bias=-6.0)
    # 25.0 mm pitch (X = ±12.5) 3.0 mm THHN guide grooves on upper & lower 30 mm flanges
    for z0, dz in [(15.0, 22.5), (-37.5, 22.5)]:
        m.add_box(-14.0, -7.5, z0, 3.0, 1.2, dz, COLOR_THHN, COLOR_COPPER_EDGE, bias=-5.0)
        m.add_box(11.0, -7.5, z0, 3.0, 1.2, dz, COLOR_THHN, COLOR_COPPER_EDGE, bias=-5.0)
    return m


def build_phase_crossover_spacer() -> Mesh3D:
    """4. Phase Crossover Spacer: 35 × 12 × 30 mm (6,100 mm³), 3.0 mm THHN crossing channels, 20 mm snap clip."""
    m = Mesh3D()
    m.add_box(-17.5, -6, -15, 35, 8, 30, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    # Rear 20.0 mm spine-waist snap clip
    m.add_box(-13, 2, -12, 26, 4, 24, COLOR_PLASTIC_ACCENT, (130, 200, 255))
    m.add_cavity(-10, 2.1, -12.1, 20, 4, 24.2, COLOR_CAVITY_FILL, COLOR_CAVITY_EDGE, bias=-8.0)
    # Diagonal 3.0 mm THHN crossing conductors separated by ≥5.0 mm solid dielectric barrier
    for t in [-12, -8, -4, 0, 4, 8, 12]:
        wx = -12.5 + (25.0 * (t + 12) / 24.0)
        wz = 12.0 - (24.0 * (t + 12) / 24.0)
        m.add_box(wx - 1.8, -6.6, wz - 2.5, 3.6, 1.4, 5, COLOR_THHN, COLOR_COPPER_EDGE, bias=-10.0)
    for t in [-12, -8, -4, 0, 4, 8, 12]:
        wx = 12.5 - (25.0 * (t + 12) / 24.0)
        wz = 12.0 - (24.0 * (t + 12) / 24.0)
        m.add_box(wx - 1.8, -0.2, wz - 2.5, 3.6, 1.4, 5, (180, 95, 32), (220, 140, 70), bias=-3.0)
    m.add_box(-16, -3.5, -14, 32, 3, 28, (52, 112, 185), (140, 210, 255), bias=-1.0)
    return m


def build_bowtie_backing_mesh() -> Mesh3D:
    """5. Full-Length Bowtie Backing Strut: 164 × 12 × 8 mm (2,000 mm³), 160 + 4 tenon, 2.45/Ø3.15 C-clip."""
    m = Mesh3D()
    # 160.0 mm active beam (X: -78..+82) + 4.0 mm root tenon (X: -82..-78) -> 164.0 mm total
    m.add_box(-78, -6, 0, 160, 12, 8, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    m.add_box(-82, -3, 2, 4, 6, 4, COLOR_PLASTIC_ACCENT, (140, 210, 255))
    # Top 2.45 mm snap throat opening into Ø3.15 mm circular cavity for 3.0 mm THHN wire
    m.add_cavity(-78, -1.23, 4.9, 155, 2.45, 3.2, COLOR_CAVITY_FILL, COLOR_CAVITY_EDGE, bias=-6.0)
    # Tip 4.2 x 6.2 x 4.2 mm daisy-chain mortise at +X end (X = +82)
    m.add_cavity(77.8, -3.1, 1.9, 4.2, 6.2, 4.2, COLOR_CAVITY_FILL, (110, 190, 255), bias=-7.0)
    # Truss lightening windows along web
    win_centers = [-60.0, -36.0, -12.0, 12.0, 36.0, 60.0]
    for cx in win_centers:
        m.add_cavity(cx - 5.0, -6.1, 1.8, 10.0, 3.0, 3.2, COLOR_CAVITY_FILL, COLOR_CAVITY_EDGE, bias=-4.0)
    return m


def build_top_hanging_cap() -> Mesh3D:
    """6. Top Hanging Cap: 44 × 18 × 30 mm (7,400 mm³), dual Ø5.0 mm eyelets, Ø3.3 M3 + 5.7×2.8 rear nut."""
    m = Mesh3D()
    m.add_box(-22, -9, -15, 44, 18, 18, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    m.add_cavity(-6.1, -4.1, -15.1, 12.2, 8.2, 10.2, COLOR_CAVITY_FILL, COLOR_CAVITY_EDGE, bias=-8.0)
    # Ø3.3 mm M3 clearance hole at Z = -10 (5.0 mm up from bottom)
    m.add_cylinder_y(0, -9.3, -8.5, -10, 1.65, sides=8, base_col=COLOR_CAVITY_FILL, edge_col=COLOR_PLASTIC_EDGE, bias=-5.0)
    # Dual Ø5.0 mm suspension eyelets at 30.0 mm spacing (X = ±15)
    m.add_box(-19, -4.5, 3, 8, 9, 12, COLOR_PLASTIC_ACCENT, (140, 210, 255))
    m.add_cylinder_y(-15, -4.6, 4.6, 9, 2.5, sides=12, base_col=COLOR_CAVITY_FILL, edge_col=COLOR_TEXT_WHITE, bias=-10.0)
    m.add_box(11, -4.5, 3, 8, 9, 12, COLOR_PLASTIC_ACCENT, (140, 210, 255))
    m.add_cylinder_y(15, -4.6, 4.6, 9, 2.5, sides=12, base_col=COLOR_CAVITY_FILL, edge_col=COLOR_TEXT_WHITE, bias=-10.0)
    return m


def build_fit_calibration_coupon() -> Mesh3D:
    """7. Fit Calibration Coupon: 90 × 50 × 10 mm (26,500 mm³), v0.4.0 6-station layout (NO raised 25 mm studs)."""
    m = Mesh3D()
    m.add_box(-45, -25, -5, 90, 50, 10, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    # Station 1: [2.9, 3.0, 3.1, 3.2] x 3.0 mm open THHN friction slots + sample 3.0 mm THHN wire
    for sx, sw in [(-38, 2.9), (-32, 3.0), (-26, 3.1), (-20, 3.2)]:
        m.add_cavity(sx - sw / 2, -19, 2.0, sw, 38, 3.1, COLOR_CAVITY_FILL, COLOR_CAVITY_EDGE, bias=-6.0)
    m.add_box(-32 - 1.4, -21, 2.4, 2.8, 42, 2.8, COLOR_THHN, COLOR_COPPER_EDGE, bias=-9.0)
    # Station 2: [2.35, 2.45, 2.55] mm C-clip snap throats over Ø3.15 mm circular cavities
    for sx, sw in [(-13, 2.35), (-7.5, 2.45), (-2, 2.55)]:
        m.add_cavity(sx - sw / 2, -18, 1.8, sw, 36, 3.3, COLOR_CAVITY_FILL, (80, 160, 230), bias=-6.0)
    # Station 3: M4 (Ø4.3 hole + 7.2x3.5 nut) + stepped 1.5 mm bare-copper clamping saddle
    m.add_box(5.5, 4.0, 3.5, 2.6, 12.0, 1.6, COLOR_COPPER, COLOR_TEXT_WHITE, bias=-8.0)
    m.add_cylinder_z(8.5, 10.0, 1.5, 5.2, 3.8, sides=6, base_col=COLOR_STEEL, edge_col=COLOR_TEXT_WHITE, bias=-11.0)
    # Station 6: 4.2 x 6.2 x 4.2 mm backing-strut root socket on top deck
    m.add_cavity(4.5, -17.0, 0.8, 4.2, 6.2, 4.3, COLOR_CAVITY_FILL, (110, 195, 255), bias=-7.0)
    # Station 4: 12 x 8 x 10 mm M3 tenon & mortise (Ø3.3 hole + 5.7x2.8 nut pocket)
    m.add_box(16, -18, 5, 12, 8, 8, COLOR_PLASTIC_ACCENT, (140, 210, 255))
    m.add_cylinder_y(22, -18.3, -17.5, 9, 1.65, sides=8, base_col=COLOR_CAVITY_FILL, edge_col=COLOR_PLASTIC_EDGE)
    m.add_cavity(16, 4, -0.2, 12.2, 8.2, 5.3, COLOR_CAVITY_FILL, COLOR_CAVITY_EDGE, bias=-8.0)
    # Station 5: 19.0 mm pitch M4 clamping holes (Y = ±9.5) alongside 25.0 mm THHN phase grooves (Y = ±12.5)
    m.add_box(32.5, -14.0, 2.2, 8.0, 3.0, 2.9, COLOR_THHN, COLOR_COPPER_EDGE, bias=-7.0)
    m.add_box(32.5, 11.0, 2.2, 8.0, 3.0, 2.9, COLOR_THHN, COLOR_COPPER_EDGE, bias=-7.0)
    m.add_cylinder_z(36.5, -9.5, 2.0, 5.2, 2.15, sides=10, base_col=COLOR_CAVITY_FILL, edge_col=COLOR_TEXT_WHITE, bias=-9.0)
    m.add_cylinder_z(36.5, 9.5, 2.0, 5.2, 2.15, sides=10, base_col=COLOR_CAVITY_FILL, edge_col=COLOR_TEXT_WHITE, bias=-9.0)
    return m


def build_spine_assembly_stack() -> Mesh3D:
    """8. Modular Spine Assembly: 674.2 × 470.0 mm (105 mm pitch, 7 M3 joints, free-hanging cone VH101R)."""
    m = Mesh3D()
    # Top Hanging Cap (tucked below Bay 1 VHF tips)
    m.add_box(-7, -3.5, 53, 14, 7, 9, COLOR_PLASTIC_ACCENT, (140, 210, 255))
    m.add_box(-5.5, -1.8, 62, 2.8, 3.6, 4.5, COLOR_PLASTIC_ACCENT, COLOR_TEXT_WHITE)
    m.add_box(2.7, -1.8, 62, 2.8, 3.6, 4.5, COLOR_PLASTIC_ACCENT, COLOR_TEXT_WHITE)

    # Bay 1 (VHF-High: 333 mm arms w/ 2 daisy-chained 164 mm struts)
    m.add_box(-11, -3.5, 41, 22, 7, 12, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    for sx in [-1, 1]:
        x0 = -36 if sx < 0 else 11
        m.add_box(x0, -4.0, 50, 25, 1.2, 2.2, COLOR_THHN, COLOR_COPPER_EDGE, bias=-5.0)
        m.add_box(x0, -4.0, 39, 25, 1.2, 2.2, COLOR_THHN, COLOR_COPPER_EDGE, bias=-5.0)

    # Spine Seg 1 + Phase Crossover 1
    m.add_box(-4.5, -2.8, 27, 9, 5.6, 14, (40, 90, 150), COLOR_PLASTIC_EDGE)
    m.add_box(-6.5, -4.2, 30, 13, 2.8, 8, COLOR_PLASTIC_ACCENT, (140, 210, 255), bias=-3.0)

    # Bay 2 (UHF: 175 mm arms w/ 1 × 164 mm strut)
    m.add_box(-11, -3.5, 15, 22, 7, 12, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    for sx in [-1, 1]:
        x0 = -24 if sx < 0 else 11
        m.add_box(x0, -4.0, 21, 13, 1.2, 2.0, COLOR_THHN, COLOR_COPPER_EDGE, bias=-5.0)
        m.add_box(x0, -4.0, 14, 13, 1.2, 2.0, COLOR_THHN, COLOR_COPPER_EDGE, bias=-5.0)

    # Slim 18 mm Center Feed Hub (Z: -15..+15) + Free-Hanging Ø20.5 mm Cone VH101R on +Y
    m.add_box(-8.5, -3.5, -15, 17, 7, 30, (52, 115, 185), (140, 210, 255), bias=-2.0)
    m.add_frustum_z(0.0, -9.0, -14.0, -3.0, r_bot=4.8, r_top=2.8, sides=10,
                    base_col=COLOR_BALUN_BODY, edge_col=COLOR_BALUN_ACCENT, bias=-9.0)
    m.add_cylinder_z(0.0, -9.0, -17.5, -14.0, 1.8, sides=8, base_col=COLOR_STEEL, edge_col=COLOR_TEXT_WHITE, bias=-10.0)

    # Bay 3 (UHF)
    m.add_box(-11, -3.5, -27, 22, 7, 12, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    for sx in [-1, 1]:
        x0 = -24 if sx < 0 else 11
        m.add_box(x0, -4.0, -18, 13, 1.2, 2.0, COLOR_THHN, COLOR_COPPER_EDGE, bias=-5.0)
        m.add_box(x0, -4.0, -25, 13, 1.2, 2.0, COLOR_THHN, COLOR_COPPER_EDGE, bias=-5.0)

    # Spine Seg 2 + Phase Crossover 2
    m.add_box(-4.5, -2.8, -41, 9, 5.6, 14, (40, 90, 150), COLOR_PLASTIC_EDGE)
    m.add_box(-6.5, -4.2, -38, 13, 2.8, 8, COLOR_PLASTIC_ACCENT, (140, 210, 255), bias=-3.0)

    # Bay 4 (VHF-High)
    m.add_box(-11, -3.5, -53, 22, 7, 12, COLOR_PLASTIC_BASE, COLOR_PLASTIC_EDGE)
    for sx in [-1, 1]:
        x0 = -36 if sx < 0 else 11
        m.add_box(x0, -4.0, -42, 25, 1.2, 2.2, COLOR_THHN, COLOR_COPPER_EDGE, bias=-5.0)
        m.add_box(x0, -4.0, -53, 25, 1.2, 2.2, COLOR_THHN, COLOR_COPPER_EDGE, bias=-5.0)

    # Straight 25 mm THHN Phase Bus + Lower-Spine Zip-Tied RG6 Coax
    m.add_box(-5.5, -4.3, -53, 1.5, 1.0, 106, COLOR_THHN, COLOR_COPPER_EDGE, bias=-4.0)
    m.add_box(4.0, -4.3, -53, 1.5, 1.0, 106, COLOR_THHN, COLOR_COPPER_EDGE, bias=-4.0)
    m.add_box(-0.9, -5.2, -62, 1.8, 1.4, 45, (70, 85, 105), COLOR_STEEL, bias=-7.0)
    return m


# -----------------------------------------------------------------------------
# CALLOUT & CARD RENDERING UTILITIES
# -----------------------------------------------------------------------------
def draw_callout_pill(draw: ImageDraw.ImageDraw, tx: float, ty: float, bx: float, by: float,
                      text: str, subtext: str = None, color: tuple = COLOR_TEXT_BLUE):
    """Draws a callout with anchor dot, leader line, and rounded badge pill."""
    t_box = FONT_CALLOUT.getbbox(text)
    tw = t_box[2] - t_box[0]
    th = t_box[3] - t_box[1]
    sw = 0
    sh = 0
    if subtext:
        s_box = FONT_CALLOUT_SUB.getbbox(subtext)
        sw = s_box[2] - s_box[0]
        sh = s_box[3] - s_box[1] + 2
    bw = max(tw, sw) + 8
    bh = th + sh + 5

    draw.ellipse([(tx - 2.0, ty - 2.0), (tx + 2.0, ty + 2.0)], fill=color, outline=COLOR_TEXT_WHITE)
    cx = bx + bw / 2
    cy = by + bh / 2
    draw.line([(tx, ty), (cx, cy)], fill=color, width=1)
    draw.rounded_rectangle([(bx, by), (bx + bw, by + bh)], radius=3, fill=(18, 24, 32), outline=color, width=1)
    draw.text((bx + 4, by + 2), text, fill=COLOR_TEXT_WHITE, font=FONT_CALLOUT)
    if subtext:
        draw.text((bx + 4, by + 2 + th + 1), subtext, fill=COLOR_TEXT_MUTED, font=FONT_CALLOUT_SUB)


def draw_card(draw: ImageDraw.ImageDraw, x0: int, y0: int, width: int, height: int,
              part_num: str, title: str, subtitle: str, qty_text: str, qty_color: tuple,
              location_str: str, mesh: Mesh3D, camera: Camera, mesh_scale: float,
              callouts: list, footer_bullets: list):
    """Draws a complete component card with header, badges, 3D viewport, and footer specs."""
    x1 = x0 + width
    y1 = y0 + height

    # 1. Main Container
    draw.rounded_rectangle([(x0, y0), (x1, y1)], radius=5, fill=COLOR_CARD_BG, outline=COLOR_CARD_BORDER, width=1)

    # 2. Card Header (height 28 px: y0 to y0 + 28)
    hdr_h = 28
    draw.rounded_rectangle([(x0, y0), (x1, y0 + hdr_h)], radius=5, fill=COLOR_CARD_HDR)
    draw.rectangle([(x0, y0 + hdr_h - 4), (x1, y0 + hdr_h)], fill=COLOR_CARD_HDR)
    draw.line([(x0, y0 + hdr_h), (x1, y0 + hdr_h)], fill=COLOR_CARD_BORDER, width=1)

    draw.text((x0 + 8, y0 + 3), f"{part_num}. {title}", fill=COLOR_TEXT_WHITE, font=FONT_CARD_TITLE)
    draw.text((x0 + 8, y0 + 15), subtitle, fill=COLOR_TEXT_CYAN, font=FONT_CARD_METRIC)

    # Qty Badge Pill (Top Right)
    q_box = FONT_BADGE.getbbox(qty_text)
    qw = q_box[2] - q_box[0] + 8
    qh = q_box[3] - q_box[1] + 3
    qx = x1 - qw - 8
    qy = y0 + 5
    draw.rounded_rectangle([(qx, qy), (qx + qw, qy + qh)], radius=3, fill=(18, 25, 33), outline=qty_color, width=1)
    draw.text((qx + 4, qy + 1), qty_text, fill=qty_color, font=FONT_BADGE)

    # 3. Location Strip (height 18 px: y0 + 28 to y0 + 46)
    loc_h = 18
    loc_y = y0 + hdr_h
    draw.rectangle([(x0, loc_y), (x1, loc_y + loc_h)], fill=COLOR_CARD_STRIP)
    draw.line([(x0, loc_y + loc_h), (x1, loc_y + loc_h)], fill=COLOR_CARD_BORDER, width=1)

    loc_lbl = "LOCATION:"
    lbl_box = FONT_LOC_LABEL.getbbox(loc_lbl)
    lbl_w = lbl_box[2] - lbl_box[0]
    draw.text((x0 + 8, loc_y + 3), loc_lbl, fill=COLOR_TEXT_GOLD, font=FONT_LOC_LABEL)
    draw.text((x0 + 12 + lbl_w, loc_y + 3), location_str, fill=COLOR_TEXT_WHITE, font=FONT_LOC_VALUE)

    # 4. 3D Mesh Viewport (Card height 220: header 28 + loc 18 = 46. Footer 42. Viewport = 132 px)
    view_cy = y0 + hdr_h + loc_h + 68
    view_cx = x0 + width / 2
    mesh.render(draw, camera, view_cx, view_cy, mesh_scale)

    # 5. Callouts (All callouts positioned strictly inside viewport y >= 50, below LOCATION strip)
    for callout in callouts:
        t3d, (rbx, rby), c_title, c_sub, c_col = callout
        tu, tv, _ = camera.project(t3d[0], t3d[1], t3d[2], view_cx, view_cy, mesh_scale)
        bx = x0 + rbx
        by = y0 + max(50, rby)
        draw_callout_pill(draw, tu, tv, bx, by, c_title, c_sub, color=c_col)

    # 6. Technical Specifications Footer (2 bullet lines)
    ftr_h = 42
    ftr_y = y1 - ftr_h
    draw.rectangle([(x0, ftr_y), (x1, y1)], fill=COLOR_CARD_HDR)
    draw.line([(x0, ftr_y), (x1, ftr_y)], fill=COLOR_CARD_BORDER, width=1)
    draw.text((x0 + 8, ftr_y + 3), "KEY TECHNICAL SPECIFICATIONS:", fill=COLOR_TEXT_CYAN, font=FONT_FOOTER_HDR)

    line_y = ftr_y + 15
    for bullet in footer_bullets[:2]:
        draw.text((x0 + 8, line_y), "•", fill=COLOR_TEXT_BLUE, font=FONT_FOOTER_HDR)
        draw.text((x0 + 16, line_y), bullet, fill=COLOR_TEXT_MUTED, font=FONT_FOOTER_TXT)
        line_y += 12


# -----------------------------------------------------------------------------
# MASTER PREVIEW GENERATOR ROUTINE
# -----------------------------------------------------------------------------
def generate_preview(output_path: str = OUTPUT_PATH) -> bool:
    """Generates the master 1800 x 800 pixel BT4-V parts preview PNG image (v0.4.0)."""
    print("=" * 78)
    print("BT4-V 3D PRINTED ANTENNA — 3D PRINTABLE PARTS PREVIEW GENERATOR (v0.4.0)")
    print(f"Canvas: {CANVAS_WIDTH} × {CANVAS_HEIGHT} px  |  Target Output: {output_path}")
    print("=" * 78)

    img = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HEIGHT), COLOR_CANVAS_BG)
    draw = ImageDraw.Draw(img)

    # 1. Top Header Banner
    draw.rectangle([(12, 6), (CANVAS_WIDTH - 12, 50)], fill=COLOR_BANNER_BG, outline=COLOR_CARD_BORDER, width=1)
    draw.text((22, 11), "BT4-V 3D PRINTED ANTENNA — 3D PRINTABLE PARTS PREVIEW", fill=COLOR_TEXT_WHITE, font=FONT_TITLE)
    draw.text(
        (22, 32),
        "Revision v0.4.0  |  Total Print Mass ~205 g (198,600 mm³ PETG/PLA)  |  7 Printable STL Models + Assembly  |  100% FreeCAD CSG",
        fill=COLOR_TEXT_CYAN,
        font=FONT_SUBTITLE,
    )

    # Top Right Badges
    badges = [
        ("REVISION v0.4.0", COLOR_TEXT_GOLD),
        ("7 STL MODELS + ASSEMBLY", COLOR_TEXT_GREEN),
        ("180×180+ mm BEDS", COLOR_TEXT_BLUE),
    ]
    bx = CANVAS_WIDTH - 22
    for b_text, b_col in reversed(badges):
        bb = FONT_BADGE.getbbox(b_text)
        bw = bb[2] - bb[0] + 12
        bh = bb[3] - bb[1] + 6
        bx -= bw
        draw.rounded_rectangle([(bx, 14), (bx + bw, 14 + bh)], radius=3, fill=(18, 25, 33), outline=b_col, width=1)
        draw.text((bx + 6, 17), b_text, fill=b_col, font=FONT_BADGE)
        bx -= 8

    # 2. Bottom Print Settings Summary Banner
    b_top = 746
    draw.rectangle([(12, b_top), (CANVAS_WIDTH - 12, 794)], fill=COLOR_BANNER_BG, outline=COLOR_CARD_BORDER, width=1)
    draw.text((22, b_top + 4), "RECOMMENDED 3D PRINT SPECIFICATIONS & v0.4.0 FABRICATION GUIDELINES:", fill=COLOR_TEXT_GOLD, font=FONT_BANNER_HDR)
    draw.text(
        (22, b_top + 17),
        "• Material: PETG (recommended for UV/window durability) or PLA   • Layer Height: 0.20 mm   • Perimeters: 3 Walls (≥1.2 mm shell)   • Infill: 30% Gyroid or Grid   • Solid Layers: 4 Top / 4 Bottom",
        fill=COLOR_TEXT_MUTED,
        font=FONT_BANNER_TXT,
    )
    draw.text(
        (22, b_top + 29),
        "• Orientation: Flat on bed (0 supports required)   • Nozzle: 0.40 mm   • Bed Compatibility: 180×180, 220×220, or 235×235 mm build plates   • Production Set: 34 pieces (~205 g, 198,600 mm³)",
        fill=COLOR_TEXT_CYAN,
        font=FONT_BANNER_TXT,
    )

    # Camera Instances
    cam_standard = Camera(eye=(85.0, -110.0, 75.0), target=(0.0, 0.0, 0.0))
    cam_flat = Camera(eye=(70.0, -90.0, 110.0), target=(0.0, 0.0, 0.0))
    cam_tall = Camera(eye=(100.0, -120.0, 50.0), target=(0.0, 0.0, 0.0))

    # Cards Geometry Setup (3 Columns × 3 Rows = 8 Cards)
    card_w = 580
    card_h = 220
    col_x = [15, 610, 1205]
    row_y = [56, 288, 520]

    # --- CARD 1: CENTER FEED HUB ---
    c1_callouts = [
        ((-9.5, -10, 0), (10, 52), "X = ±9.5 mm M4 Posts", "19 mm Pitch + 1.5 mm Saddles", COLOR_TEXT_GOLD),
        ((0, -19.5, -18), (344, 52), "Free-Hanging VH101R", "Ø20.5 mm Cone on +Y Posts", COLOR_TEXT_BLUE),
        ((0, 0, 42.5), (10, 146), "M3 Joint + Nut Pocket", "Ø3.3 Hole & 5.7×2.8 Rear Hex", COLOR_TEXT_CYAN),
        ((0, -9, -22), (344, 146), "5.0 × 2.2 mm Zip-Tie", "Lower-Spine RG6 Strain Slot", COLOR_TEXT_PURPLE),
    ]
    c1_bullets = [
        "Slim 18 mm hub (75 mm active, 105 mm bay pitch) — no recessed balun cavity.",
        "X=±9.5 mm M4×20 clamps + 1.5 mm saddles on 25 mm THHN bus; free-hanging VH101R.",
    ]
    draw_card(draw, col_x[0], row_y[0], card_w, card_h,
              "01", "CENTER FEED HUB", "stl/BT4V_Center_Feed.stl  •  40 × 18 × 85 mm  •  24,000 mm³",
              "1 REQUIRED", COLOR_TEXT_GREEN, "Spine Center — 75 mm Active Span Between Bay 2 & Bay 3",
              build_center_feed_hub(), cam_tall, 1.25, c1_callouts, c1_bullets)

    # --- CARD 2: WHISKER BAY BRACKET ---
    c2_callouts = [
        ((-25, 0, 5.5), (10, 52), "4 × Wing Sockets", "4.2×6.2×4.2 Strut Mortises", COLOR_TEXT_BLUE),
        ((-9.5, -10, 0), (344, 52), "X = ±9.5 mm M4 Clamps", "19 mm Pitch + 1.5 mm Saddles", COLOR_TEXT_GOLD),
        ((0, 0, 20), (10, 146), "M3 Joint + Nut Pocket", "Ø3.3 Hole & 5.7×2.8 Rear Hex", COLOR_TEXT_CYAN),
        ((0, -9, 8), (344, 146), "5.0 × 2.2 mm Zip-Tie", "Central RG6 Strain-Relief Slot", COLOR_TEXT_PURPLE),
    ]
    c2_bullets = [
        "105.0 mm bay pitch; X=±9.5 mm M4×20 clamps alongside 25 mm THHN phase grooves.",
        "4 wing sockets lock 164 mm struts (25.5°/32.5°); central 5.0×2.2 mm zip-tie slot.",
    ]
    draw_card(draw, col_x[1], row_y[0], card_w, card_h,
              "02", "WHISKER BAY BRACKET", "stl/BT4V_Bay_Bracket.stl  •  50 × 18 × 40 mm  •  19,000 mm³",
              "4 REQUIRED", COLOR_TEXT_GREEN, "Bays 1, 2, 3, & 4 (105.0 mm Center-to-Center Array Pitch)",
              build_whisker_bay_bracket(), cam_standard, 1.78, c2_callouts, c2_bullets)

    # --- CARD 3: SPINE SEGMENT ---
    c3_callouts = [
        ((-10, 0, 0), (10, 52), "20 × 30 mm Waist", "Crossover Spacer Snap Seat", COLOR_TEXT_BLUE),
        ((0, 0, 24), (344, 52), "75 mm Active Span", "Exact 105.0 mm Bay Pitch", COLOR_TEXT_GOLD),
        ((0, 0, 42.5), (10, 146), "Ø3.3 mm M3 Joint", "+ 5.7 × 2.2 mm Rear Nut Hex", COLOR_TEXT_CYAN),
        ((12.5, -7, -26), (344, 146), "25 mm THHN Grooves", "3.2 × 3.0 mm Insulated Bus", COLOR_TEXT_PURPLE),
    ]
    c3_bullets = [
        "75.0 mm active span sets exact 105.0 mm pitch between outer VHF & inner UHF bays.",
        "20×30 mm crossover waist; Ø3.3 mm M3 joint with rear 5.7×2.2 mm nut pocket.",
    ]
    draw_card(draw, col_x[2], row_y[0], card_w, card_h,
              "03", "SPINE SEGMENT", "stl/BT4V_Spine_Segment.stl  •  30 × 14 × 85 mm  •  15,500 mm³",
              "2 REQUIRED", COLOR_TEXT_GREEN, "Outer Inter-Bay Struts — 75 mm Active (Bay 1–2 & Bay 3–4)",
              build_spine_segment(), cam_tall, 1.32, c3_callouts, c3_bullets)

    # --- CARD 4: PHASE CROSSOVER SPACER ---
    c4_callouts = [
        ((-8, -6, 8), (10, 52), "3.0 mm THHN Channels", "180° Diagonal Transposition", COLOR_TEXT_BLUE),
        ((0, -2, 0), (344, 52), "Dielectric Barrier", "≥5.0 mm Solid Isolation", COLOR_TEXT_GOLD),
        ((0, 5, 0), (10, 146), "20 mm Waist Snap Clip", "Tool-Free Spine Retention", COLOR_TEXT_CYAN),
        ((8, 0, -8), (344, 146), "25.0 mm Bus Pitch", "Dual-Plane Insulated Routing", COLOR_TEXT_PURPLE),
    ]
    c4_bullets = [
        "Crosses 3.0 mm OD THHN phase lines 180° with ≥5.0 mm solid dielectric barrier.",
        "Rear C-clip snaps securely onto the 20 × 30 mm mid-span Spine Segment waist.",
    ]
    draw_card(draw, col_x[0], row_y[1], card_w, card_h,
              "04", "PHASE CROSSOVER SPACER", "stl/BT4V_Phase_Crossover.stl  •  35 × 12 × 30 mm  •  6,100 mm³",
              "2 REQUIRED", COLOR_TEXT_GREEN, "Mid-Span on 20 × 30 mm Waists of Spine Segments 1 & 2",
              build_phase_crossover_spacer(), cam_standard, 2.05, c4_callouts, c4_bullets)

    # --- CARD 5: FULL-LENGTH BACKING STRUT ---
    c5_callouts = [
        ((-52, 0, 6), (10, 52), "2.45 mm Snap Throat", "Ø3.15 Cavity for 3.0 mm THHN", COLOR_TEXT_BLUE),
        ((0, 0, 4), (336, 52), "164 mm Bed-Friendly", "160 Active + 4 Tenon (180+ Bed)", COLOR_TEXT_GOLD),
        ((-80, 0, 4), (10, 146), "4.0 mm Root Tenon", "1/arm 175 UHF [8], 2/arm VHF [16]", COLOR_TEXT_PURPLE),
        ((80, 0, 4), (356, 146), "4.2 mm Tip Mortise", "2/arm Daisy-Chain (333 mm VHF)", COLOR_TEXT_CYAN),
    ]
    c5_bullets = [
        "160 mm active + 4 mm tenon (164 mm total) prints flat on 180×180+ mm build plates.",
        "2.45 mm throat / Ø3.15 mm cavity grips 3.0 mm THHN: 1/arm 175 mm UHF [8], 2/arm 333 mm VHF [16].",
    ]
    draw_card(draw, col_x[1], row_y[1], card_w, card_h,
              "05", "FULL-LENGTH BACKING STRUT", "stl/BT4V_Bowtie_Backing.stl  •  164 × 12 × 8 mm  •  2,000 mm³",
              "24 REQUIRED", COLOR_TEXT_GREEN, "1/arm 175 mm UHF [8], 2/arm 333 mm VHF [16]",
              build_bowtie_backing_mesh(), cam_flat, 0.94, c5_callouts, c5_bullets)

    # --- CARD 6: TOP HANGING CAP ---
    c6_callouts = [
        ((-15, 0, 9), (10, 52), "Dual Ø5.0 mm Eyelets", "30 mm Spacing (32.5 mm Tuck)", COLOR_TEXT_BLUE),
        ((15, 0, 9), (342, 52), "Zero Extra Hook Height", "Tucked Below Bay 1 VHF Tips", COLOR_TEXT_GOLD),
        ((0, 0, -12), (10, 146), "Bottom Spine Mortise", "Mates to Bay 1 Top Tenon", COLOR_TEXT_CYAN),
        ((0, -9, -10), (342, 146), "Ø3.3 mm M3 Joint", "+ 5.7 × 2.8 mm Rear Nut Hex", COLOR_TEXT_PURPLE),
    ]
    c6_bullets = [
        "Dual Ø5.0 mm eyelets (30 mm spacing) tucked 32.5 mm below Bay 1 VHF whisker tips.",
        "Locks onto Bay 1 tenon via Ø3.3 mm M3 bolt and rear 5.7 × 2.8 mm nut pocket.",
    ]
    draw_card(draw, col_x[2], row_y[1], card_w, card_h,
              "06", "TOP HANGING CAP", "stl/BT4V_Hanging_Cap.stl  •  44 × 18 × 30 mm  •  7,400 mm³",
              "1 REQUIRED", COLOR_TEXT_GREEN, "Top Spine Cap — Tucked 32.5 mm Below Bay 1 VHF Tips",
              build_top_hanging_cap(), cam_standard, 2.05, c6_callouts, c6_bullets)

    # --- CARD 7: FIT CALIBRATION COUPON ---
    c7_callouts = [
        ((-28, 0, 3), (8, 52), "[2.9–3.2] & [2.35–2.55]", "Friction Slots & Ø3.15 C-Clips", COLOR_TEXT_BLUE),
        ((36.5, -9.5, 5), (348, 52), "19 mm M4 + 25 mm Bus", "Offset Posts & 4.2×6.2×4.2 Socket", COLOR_TEXT_GOLD),
        ((8.5, 10, 4), (8, 146), "M4 + 1.5 mm Saddle", "Ø4.3 Hole, 7.2 Hex & Bare Seat", COLOR_TEXT_CYAN),
        ((22, -16, 8), (366, 146), "M3 Joint + Nut Pocket", "12×8×10 Tenon & 5.7×2.8 Hex", COLOR_TEXT_PURPLE),
    ]
    c7_bullets = [
        "Tests [2.9–3.2] THHN slots, [2.35–2.55] (Ø3.15) C-clips, and 4.2×6.2×4.2 socket.",
        "Verifies M4 + 1.5 mm saddle, M3 joint + nut pocket, and 19 mm M4 / 25 mm grooves.",
    ]
    draw_card(draw, col_x[0], row_y[2], card_w, card_h,
              "07", "FIT CALIBRATION COUPON", "stl/BT4V_Fit_Coupon.stl  •  90 × 50 × 10 mm  •  26,500 mm³",
              "PRINT FIRST", COLOR_TEXT_GOLD, "6-Station Slicer Calibration Bench Test (Print First)",
              build_fit_calibration_coupon(), cam_flat, 1.35, c7_callouts, c7_bullets)

    # --- CARD 8: MODULAR SPINE ASSEMBLY ---
    c8_callouts = [
        ((0, 0, 56), (16, 52), "8-Pc / 7-Joint M3 Spine", "105.0 mm Pitch • 315.0 mm Active Span", COLOR_TEXT_BLUE),
        ((24, -4, 48), (855, 52), "674.2 × 470.0 mm Array", "Fits 700 × 500 mm Top Window Pane", COLOR_TEXT_GOLD),
        ((0, -9, -10), (16, 146), "Free-Hanging Ø20.5 Cone", "RCA VH101R on Slim 18 mm Feed Hub", COLOR_TEXT_CYAN),
        ((0, -5, -38), (855, 146), "Lower-Spine Zip-Tie Relief", "RG6 Coax Anchored to 5.0×2.2 Slots", COLOR_TEXT_PURPLE),
    ]
    c8_bullets = [
        "8-piece / 7-joint M3 captured-nut spine (105.0 mm bay pitch, 315.0 mm active span, ~205 g set).",
        "674.2 × 470.0 mm array fits 700 × 500 mm top window pane; free-hanging VH101R + zip-tie RG6 relief.",
    ]
    assembly_w = 1175
    draw_card(draw, col_x[1], row_y[2], assembly_w, card_h,
              "08", "MODULAR SPINE ASSEMBLY", "674.2 × 470.0 mm (700 × 500 mm Top Window Pane)  •  ~205 g Set",
              "34 PIECES TOTAL", COLOR_TEXT_PURPLE,
              "8-Piece / 7-Joint M3 Captured-Nut Spine • Free-Hanging VH101R & Lower-Spine Zip-Tie Relief",
              build_spine_assembly_stack(), cam_standard, 1.22, c8_callouts, c8_bullets)

    # Save deliverable PNG
    out_dir = os.path.dirname(output_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    img.save(output_path, format="PNG", optimize=True)

    if not os.path.exists(output_path):
        raise FileNotFoundError(f"Export failed: {output_path} does not exist.")

    file_size = os.path.getsize(output_path)
    with Image.open(output_path) as chk_img:
        dims = chk_img.size

    print(f"Generated deliverable: {output_path}")
    print(f"Image Resolution: {dims[0]} × {dims[1]} px")
    print(f"File Size: {file_size:,} bytes ({file_size / 1024:.1f} kB)")

    if dims != (CANVAS_WIDTH, CANVAS_HEIGHT):
        raise ValueError(f"Canvas size mismatch: got {dims}, expected ({CANVAS_WIDTH}, {CANVAS_HEIGHT})")
    if file_size <= MIN_FILE_SIZE_BYTES:
        raise ValueError(f"File size too small: {file_size} bytes (must exceed {MIN_FILE_SIZE_BYTES} bytes)")

    print("[PASS] Verification successful: 1800x800 px, >10 kB, all 7 STL parts + assembly rendered.")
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
            print(f"[bt4v_preview] ERROR: Unrecognized CLI flag: {arg}", file=sys.stderr, flush=True)
            sys.exit(2)
        positional.append(arg)

    if len(positional) > 1:
        print(
            f"[bt4v_preview] ERROR: Expected at most 1 positional output_path argument, got {len(positional)}: {positional}",
            file=sys.stderr,
            flush=True,
        )
        sys.exit(2)

    if len(positional) == 1:
        if not positional[0].strip():
            print("[bt4v_preview] ERROR: Output path argument must not be empty.", file=sys.stderr, flush=True)
            sys.exit(2)
        return positional[0]

    default_out = os.environ.get("OUT_PATH", OUTPUT_PATH)
    if not default_out or not default_out.strip():
        print("[bt4v_preview] ERROR: Output path must not be empty.", file=sys.stderr, flush=True)
        sys.exit(2)
    return default_out


if __name__ == "__main__":
    out_target = parse_args(sys.argv[1:])
    try:
        success = generate_preview(out_target)
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"[bt4v_preview] ERROR: {e}", file=sys.stderr, flush=True)
        import traceback
        traceback.print_exc()
        sys.exit(1)
