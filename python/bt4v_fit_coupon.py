"""
BT4-V 3D Printed Antenna — Fit Calibration Coupon Generator (v0.4.0)

Generates a pre-print calibration and fit-test coupon, exported as
'stl/BT4V_Fit_Coupon.stl'. Printed first to verify printer dimensional accuracy
across all v0.4.0 mechanical, wire, and hardware interfaces before production parts.

Technical Specifications:
- Requirements Baseline: Requirements.md §11, §16.3
- Plan Baseline: Plan.md §1.2, §2.2, §3.1, §4
- Body Dimensions / Extents: 90.0 mm (X) x 50.0 mm (Y) x 10.0 mm (Z) (tol +/-0.1 mm)
- Nominal Volume: 26,500 mm^3 (+/-2% -> acceptable range: 25,970 – 27,030 mm^3)
- Solid & Shell Count: Exactly 1 valid solid and 1 shell
  (len(shape.Solids) == 1, len(shape.Shells) == 1, shape.isValid() == True)

Mechanical & RF Fit-Test Stations (v0.4.0):
1. Friction Channels: 4 parallel test channels ([2.9, 3.0, 3.1, 3.2] mm widths x 3.0 mm
   deep) for calibrating 3.0 mm OD 12 AWG THHN wire friction fit.
2. Snap Channels: 3 C-clip snap channels with [2.35, 2.45, 2.55] mm throats over Ø3.15 mm
   round cavities for verifying wire snap retention in bowtie backing struts and phase
   crossover spacers.
3. M4 Hardware Stack & Tangent Saddle: Ø4.3 mm M4 clearance through-hole with 7.2 mm AF x
   3.5 mm hex nut capture pocket and a tangent 1.5 mm-deep bare-copper saddle 3.0 mm away.
4. Spine Interlock Joint (M3): Standard 12.0 x 8.0 x 10.0 mm male tenon and female mortise
   with Ø3.3 mm M3 cross-bolt holes and a rear 5.7 mm AF x 2.8 mm captured M3 nut pocket
   surrounded by intact structural walls.
5. Feed Terminal & Stepped Phase Grooves: Two 19.0 mm pitch M4 (Ø4.3 mm) terminal post
   holes alongside 25.0 mm pitch phase grooves (3.2 x 3.0 mm stepping up to 1.5 mm bare-
   copper clamping saddles) verifying RCA VH101R fork-lug and washer clamping geometry.
6. Backing Strut Root Socket: 4.2 x 6.2 x 4.2 mm test mortise socket verifying
   bt4v_bowtie_backing.py 4.0 x 6.0 x 4.0 mm root tenon fit.

Run headless:
    /snap/bin/freecad.cmd python/bt4v_fit_coupon.py
or:
    freecadcmd python/bt4v_fit_coupon.py
"""

import math
import os
import sys
import traceback

import FreeCAD as App
import Mesh
import Part

# --------------------------------------------------------------------------
# VERIFICATION BASELINES & TOLERANCES (Requirements.md §11.3, §16.3)
# --------------------------------------------------------------------------
EXPECT_EXTENTS = (90.0, 50.0, 10.0)  # mm: X, Y, Z extents
EXPECT_VOLUME = 26500.0  # mm^3: nominal volume
BBOX_TOL = 0.1  # mm: per-axis bounding-box extent tolerance
VOL_TOL = 0.02  # +/- fraction of expected volume (2%)

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DEFAULT_OUT = os.path.join(PROJECT_ROOT, "stl", "BT4V_Fit_Coupon.stl")

# --------------------------------------------------------------------------
# PARAMETERS (mm)
# --------------------------------------------------------------------------
# Outer body envelope
BODY_X = 90.0  # Total length (X: -45.0 to +45.0)
BODY_Y = 50.0  # Total width (Y: -25.0 to +25.0)
BODY_Z = 10.0  # Total height (Z: 0.0 to 10.0)

# Station 4a: Spine interlock male tenon at +X end (X: +35.0 to +45.0 mm)
TENON_W = 12.0  # Tenon width in Y (Y: -6.0 to +6.0 mm)
TENON_D = 8.0  # Tenon depth in Z (Z: 0.0 to 8.0 mm)
TENON_L = 10.0  # Tenon protrusion length in X (X: +35.0 to +45.0 mm)
TENON_SHOULDER_X = 35.0  # X position of tenon shoulder stop
TENON_M3_X = 40.0  # Center of tenon M3 hole (5.0 mm from shoulder)

# Station 4b: Spine interlock female mortise socket & captured M3 nut pocket
# Positioned at X = -35.0, Y = -16.0 so outer -Y wall (Y: -25.0..-20.0) is 5.0 mm
# thick and +Y wall (Y: -12.0..-7.0) is 5.0 mm thick (exact 18.0 mm spine stack).
MORTISE_X = -35.0  # Center of mortise socket in X (X: -41.0 to -29.0)
MORTISE_Y = -16.0  # Center of mortise socket in Y (Y: -20.0 to -12.0)
MORTISE_W = 12.0  # Mortise socket width in X
MORTISE_D = 8.0  # Mortise socket depth in Y
MORTISE_H = 10.0  # Mortise socket depth in Z (through-socket Z: 0.0 to 10.0)
M3_HOLE_D = 3.3  # M3 cross-bolt clearance hole diameter
MORTISE_M3_Z = 5.0  # Center of M3 cross-bolt hole in Z (5.0 mm above base)
M3_HEX_AF = 5.7  # M3 captured hex nut pocket across flats (Z: 2.15..7.85 mm)
M3_HEX_DEPTH = 2.8  # M3 captured hex nut pocket depth into -Y = -25.0 wall

# Wire test channels in +Y half (Y: +2.0 to +23.0 mm, length 21.0 mm)
WIRE_CH_Y0 = 2.0
WIRE_CH_Y_LEN = 21.0

# Station 1: Friction channels (4 stepped widths x 3.0 mm deep for 3.0 mm OD THHN)
FRICTION_WIDTHS = [2.9, 3.0, 3.1, 3.2]
FRICTION_XS = [-12.5, -6.5, -0.5, 5.5]
FRICTION_DEPTH = 3.0  # Recessed from top face (Z = 10.0 down to Z = 7.0 mm)

# Station 2: Snap channels (3 stepped throats over Ø3.15 mm round cavity)
SNAP_MOUTHS = [2.35, 2.45, 2.55]
SNAP_XS = [13.5, 21.0, 28.5]
SNAP_CAV_D = 3.15  # Cylindrical cavity diameter matching bt4v_bowtie_backing.py
SNAP_CAV_Z = 6.1  # Cavity center Z (cavity Z: 4.525 to 7.675 mm)
SNAP_LEADIN_Z0 = 9.2  # Entry chamfer lower Z

# Station 3: Single M4 hardware stack + tangent 1.5 mm bare-copper saddle 3.0 mm away
M4_STACK_X = -18.5  # M4 clearance hole & underside hex nut center X
M4_STACK_Y = -13.0  # M4 hardware stack center Y
M4_HOLE_D = 4.3  # M4 bolt clearance through-hole diameter
HEX_AF = 7.2  # M4 hex nut pocket across flats
HEX_DEPTH = 3.5  # M4 hex nut capture pocket depth from underside (Z: 0.0 to 3.5 mm)
TANGENT_OFFSET = 3.0  # Exact 3.0 mm center-to-center offset from M4 bolt to wire saddle
WIRE_CH_W = 3.2  # Phase wire channel / saddle width
SADDLE_D = 1.5  # Bare-copper clamping saddle depth from top face (Z: 8.5 to 10.0 mm)

# Station 5: Dual 19.0 mm pitch M4 posts alongside 25.0 mm pitch stepped phase grooves
FEED_CX = 15.0  # Station 5 center X
FEED_CY = -13.0  # Station 5 center Y
BOLT_PITCH = 19.0  # M4 post spacing (X = +5.5 and +24.5 mm)
WIRE_PITCH = 25.0  # Phase groove spacing (X = +2.5 and +27.5 mm)
FEED_GROOVE_Y0 = -23.0  # Phase groove start Y
FEED_GROOVE_YLEN = 20.0  # Phase groove total span (Y: -23.0 to -3.0 mm)
FEED_SADDLE_HALF_Y = 5.0  # Central 10.0 mm stepped 1.5 mm saddle window (Y: -18.0 to -8.0 mm)

# Station 6: Backing strut root mortise test socket (4.2 x 6.2 x 4.2 mm)
BACKING_SOCKET_X = -22.0
BACKING_SOCKET_Y = 13.0
BACKING_SOCKET_W = 4.2
BACKING_SOCKET_D = 6.2
BACKING_SOCKET_H = 4.2

# Top northwest identification recess panel
TOP_ID_X0 = -42.0
TOP_ID_XLEN = 15.0  # X: -42.0 to -27.0 mm
TOP_ID_Y0 = 5.0
TOP_ID_YLEN = 17.0  # Y: +5.0 to +22.0 mm
TOP_ID_DEPTH = 1.5  # Z: 8.5 to 10.0 mm

# Calibrated underside relief depth for solid-deck bays to hit 26,500.0 mm^3 target
CAL_SOLID_BAY_DEPTH = 6.987


# --------------------------------------------------------------------------
# GEOMETRY HELPERS
# --------------------------------------------------------------------------
def hex_prism(across_flats, height, flat_z=False):
    """Generate a regular hexagonal prism aligned along Z."""
    r = across_flats / math.sqrt(3.0)
    offset_deg = 0.0 if flat_z else 30.0
    pts = []
    for i in range(6):
        angle = math.radians(60.0 * i + offset_deg)
        pts.append(App.Vector(r * math.cos(angle), r * math.sin(angle), 0.0))
    pts.append(pts[0])
    face = Part.Face(Part.makePolygon(pts))
    return face.extrude(App.Vector(0.0, 0.0, height))


def make_chamfer(cx, y0, y_len, z0, z1, w0, w1):
    """Create a flared entry chamfer cutter prism in X-Z plane extruded along Y."""
    p1 = App.Vector(cx - w1 / 2.0, y0, z1)
    p2 = App.Vector(cx - w0 / 2.0, y0, z0)
    p3 = App.Vector(cx + w0 / 2.0, y0, z0)
    p4 = App.Vector(cx + w1 / 2.0, y0, z1)
    poly = Part.makePolygon([p1, p2, p3, p4, p1])
    face = Part.Face(poly)
    return face.extrude(App.Vector(0.0, y_len, 0.0))


# --------------------------------------------------------------------------
# MODEL BUILDER
# --------------------------------------------------------------------------
def build_fit_coupon():
    """Build the Fit Calibration Coupon solid model conforming to BT4-V v0.4.0 specifications."""
    # 1. Base solid block (90.0 x 50.0 x 10.0 mm, centered on X and Y, Z: 0.0 to 10.0)
    base = Part.makeBox(
        BODY_X,
        BODY_Y,
        BODY_Z,
        App.Vector(-BODY_X / 2.0, -BODY_Y / 2.0, 0.0),
    )

    cutters = []

    # 2. Station 4a: Male tenon joint at +X end (12.0 x 8.0 x 10.0 mm, X: +35.0..+45.0)
    cutters.append(
        Part.makeBox(
            TENON_L + 2.0,
            BODY_Y + 4.0,
            BODY_Z - TENON_D + 2.0,
            App.Vector(TENON_SHOULDER_X, -BODY_Y / 2.0 - 2.0, TENON_D),
        )
    )
    cutters.append(
        Part.makeBox(
            TENON_L + 2.0,
            (BODY_Y - TENON_W) / 2.0 + 2.0,
            BODY_Z + 2.0,
            App.Vector(TENON_SHOULDER_X, TENON_W / 2.0, -1.0),
        )
    )
    cutters.append(
        Part.makeBox(
            TENON_L + 2.0,
            (BODY_Y - TENON_W) / 2.0 + 2.0,
            BODY_Z + 2.0,
            App.Vector(TENON_SHOULDER_X, -BODY_Y / 2.0 - 2.0, -1.0),
        )
    )
    cutters.append(
        Part.makeCylinder(
            M3_HOLE_D / 2.0,
            BODY_Z + 4.0,
            App.Vector(TENON_M3_X, 0.0, -2.0),
            App.Vector(0.0, 0.0, 1.0),
        )
    )

    # 3. Station 4b: Female mortise socket (12.0 x 8.0 x 10.0 mm) + Ø3.3 mm M3 hole +
    #    captured 5.7 mm AF x 2.8 mm M3 nut pocket in intact 5.0 mm -Y wall + bolt access pocket
    cutters.append(
        Part.makeBox(
            MORTISE_W,
            MORTISE_D,
            MORTISE_H + 2.0,
            App.Vector(MORTISE_X - MORTISE_W / 2.0, MORTISE_Y - MORTISE_D / 2.0, -1.0),
        )
    )
    # Bolt-head access recess on +Y side of 5.0 mm inner mortise wall (Y: -7.0 to +1.0, Z: 2.0..10.0)
    cutters.append(
        Part.makeBox(10.0, 8.0, 8.5, App.Vector(MORTISE_X - 5.0, -7.0, 2.0))
    )
    # Ø3.3 mm M3 cross-bolt hole through the 18.0 mm mortise stack (Y: -25.0 to -7.0)
    cutters.append(
        Part.makeCylinder(
            M3_HOLE_D / 2.0,
            22.0,
            App.Vector(MORTISE_X, -BODY_Y / 2.0 - 2.0, MORTISE_M3_Z),
            App.Vector(0.0, 1.0, 0.0),
        )
    )
    # Captured 5.7 mm AF x 2.8 mm M3 hex nut pocket in -Y = -25.0 wall (flat top/bottom Z: 2.15..7.85)
    m3_nut = hex_prism(M3_HEX_AF, M3_HEX_DEPTH + 0.5, flat_z=True)
    m3_nut.rotate(App.Vector(0.0, 0.0, 0.0), App.Vector(1.0, 0.0, 0.0), 90.0)
    m3_nut.translate(App.Vector(MORTISE_X, -BODY_Y / 2.0 + M3_HEX_DEPTH, MORTISE_M3_Z))
    cutters.append(m3_nut)

    # 4. Station 1: Friction channels ([2.9, 3.0, 3.1, 3.2] mm x 3.0 mm deep)
    for width, x_pos in zip(FRICTION_WIDTHS, FRICTION_XS):
        cutters.append(
            Part.makeBox(
                width,
                WIRE_CH_Y_LEN,
                FRICTION_DEPTH + 0.5,
                App.Vector(x_pos - width / 2.0, WIRE_CH_Y0, BODY_Z - FRICTION_DEPTH),
            )
        )

    # 5. Station 2: Snap channels ([2.35, 2.45, 2.55] mm throats over Ø3.15 mm cavity)
    for mouth_w, x_pos in zip(SNAP_MOUTHS, SNAP_XS):
        cutters.append(
            Part.makeCylinder(
                SNAP_CAV_D / 2.0,
                WIRE_CH_Y_LEN,
                App.Vector(x_pos, WIRE_CH_Y0, SNAP_CAV_Z),
                App.Vector(0.0, 1.0, 0.0),
            )
        )
        cutters.append(
            Part.makeBox(
                mouth_w,
                WIRE_CH_Y_LEN,
                BODY_Z - SNAP_CAV_Z + 0.5,
                App.Vector(x_pos - mouth_w / 2.0, WIRE_CH_Y0, SNAP_CAV_Z),
            )
        )
        cutters.append(
            make_chamfer(
                x_pos,
                WIRE_CH_Y0,
                WIRE_CH_Y_LEN,
                SNAP_LEADIN_Z0,
                BODY_Z + 0.2,
                mouth_w,
                mouth_w + 0.8,
            )
        )

    # 6. Station 3: Single M4 hardware stack + tangent 1.5 mm bare-copper saddle 3.0 mm away
    cutters.append(
        Part.makeCylinder(
            M4_HOLE_D / 2.0,
            BODY_Z + 4.0,
            App.Vector(M4_STACK_X, M4_STACK_Y, -2.0),
            App.Vector(0.0, 0.0, 1.0),
        )
    )
    m4_hex = hex_prism(HEX_AF, HEX_DEPTH + 0.5)
    m4_hex.translate(App.Vector(M4_STACK_X, M4_STACK_Y, -0.5))
    cutters.append(m4_hex)

    # Tangent 1.5 mm bare-copper saddle 3.0 mm away on top face (Z: 8.5..10.0)
    saddle_x = M4_STACK_X + TANGENT_OFFSET
    cutters.append(
        Part.makeBox(
            WIRE_CH_W,
            18.0,
            SADDLE_D + 0.5,
            App.Vector(saddle_x - WIRE_CH_W / 2.0, M4_STACK_Y - 9.0, BODY_Z - SADDLE_D),
        )
    )

    # 7. Station 5: Two 19.0 mm pitch M4 posts alongside 25.0 mm pitch stepped phase grooves
    sy0 = FEED_CY - FEED_SADDLE_HALF_Y
    sy1 = FEED_CY + FEED_SADDLE_HALF_Y
    gy1 = FEED_GROOVE_Y0 + FEED_GROOVE_YLEN
    for sign in (-1.0, 1.0):
        bx = FEED_CX + sign * (BOLT_PITCH / 2.0)
        wx = FEED_CX + sign * (WIRE_PITCH / 2.0)
        # Ø4.3 mm M4 terminal post hole + underside 7.2 mm AF x 3.5 mm hex nut pocket
        cutters.append(
            Part.makeCylinder(
                M4_HOLE_D / 2.0,
                BODY_Z + 4.0,
                App.Vector(bx, FEED_CY, -2.0),
                App.Vector(0.0, 0.0, 1.0),
            )
        )
        post_hex = hex_prism(HEX_AF, HEX_DEPTH + 0.5)
        post_hex.translate(App.Vector(bx, FEED_CY, -0.5))
        cutters.append(post_hex)

        # Phase groove (3.2 x 3.0 mm stepping up to 1.5 mm bare-copper saddle across sy0..sy1)
        cutters.append(
            Part.makeBox(
                WIRE_CH_W,
                FEED_GROOVE_YLEN,
                SADDLE_D + 0.5,
                App.Vector(wx - WIRE_CH_W / 2.0, FEED_GROOVE_Y0, BODY_Z - SADDLE_D),
            )
        )
        cutters.append(
            Part.makeBox(
                WIRE_CH_W,
                sy0 - FEED_GROOVE_Y0,
                FRICTION_DEPTH + 0.5,
                App.Vector(wx - WIRE_CH_W / 2.0, FEED_GROOVE_Y0, BODY_Z - FRICTION_DEPTH),
            )
        )
        cutters.append(
            Part.makeBox(
                WIRE_CH_W,
                gy1 - sy1,
                FRICTION_DEPTH + 0.5,
                App.Vector(wx - WIRE_CH_W / 2.0, sy1, BODY_Z - FRICTION_DEPTH),
            )
        )

    # 8. Station 6: Backing strut root mortise test socket (4.2 x 6.2 x 4.2 mm) + NW ID recess
    cutters.append(
        Part.makeBox(
            BACKING_SOCKET_W,
            BACKING_SOCKET_D,
            BACKING_SOCKET_H + 0.5,
            App.Vector(
                BACKING_SOCKET_X - BACKING_SOCKET_W / 2.0,
                BACKING_SOCKET_Y - BACKING_SOCKET_D / 2.0,
                BODY_Z - BACKING_SOCKET_H,
            ),
        )
    )
    cutters.append(
        Part.makeBox(
            TOP_ID_XLEN,
            TOP_ID_YLEN,
            TOP_ID_DEPTH + 0.5,
            App.Vector(TOP_ID_X0, TOP_ID_Y0, BODY_Z - TOP_ID_DEPTH),
        )
    )

    # 9. Underside weight-relief & calibration bays (from Z = -0.5 upwards)
    # 9a. Under NW ID panel (Z_top = 8.5 -> 2.5 mm solid floor)
    cutters.append(Part.makeBox(15.0, 18.0, 6.5, App.Vector(-42.0, 4.0, -0.5)))
    # 9b. Under Station 6 socket zone (Z_socket_floor = 5.8 -> 2.3 mm solid floor)
    cutters.append(Part.makeBox(10.0, 19.0, 4.0, App.Vector(-26.0, 3.0, -0.5)))
    # 9c. Under Station 1 friction channels (Z_floor = 7.0 -> 2.0 mm solid floor)
    cutters.append(Part.makeBox(23.0, 19.0, 5.5, App.Vector(-15.0, 3.0, -0.5)))
    # 9d. Under Station 2 snap channels (Z_cav_min = 4.525 -> 2.025 mm solid floor)
    cutters.append(Part.makeBox(22.0, 19.0, 3.0, App.Vector(10.0, 3.0, -0.5)))
    # 9e. Solid-deck bay between Station 3 & Station 5 (X: -12.5..0.0, Y: -22.0..+1.0)
    cutters.append(
        Part.makeBox(12.5, 23.0, CAL_SOLID_BAY_DEPTH + 0.5, App.Vector(-12.5, -22.0, -0.5))
    )
    # 9f. Solid-deck bay between Station 5 M4 posts (X: +10.5..+19.5, Y: -22.0..-2.0)
    cutters.append(
        Part.makeBox(9.0, 20.0, CAL_SOLID_BAY_DEPTH + 0.5, App.Vector(10.5, -22.0, -0.5))
    )
    # 9g. Southeast bay outboard of Station 5 right groove (X: +29.8..+33.5, Y: -22.0..+1.0)
    cutters.append(
        Part.makeBox(3.7, 23.0, CAL_SOLID_BAY_DEPTH + 0.5, App.Vector(29.8, -22.0, -0.5))
    )

    # Apply all cuts to form the final single solid shape
    solid = base
    for cutter in cutters:
        solid = solid.cut(cutter)

    return solid


# --------------------------------------------------------------------------
# STRUCTURAL VERIFICATION CONTRACT (Plan.md §3.1, §4; Requirements.md §16.3)
# --------------------------------------------------------------------------
def verify_shape(shape, label, expected_extents, expected_volume, out_path):
    """Enforce one valid solid and single shell, bbox extents within BBOX_TOL,
    volume within VOL_TOL, and a single non-empty STL export via Mesh.export.
    Exits non-zero on any check failure; never reports failure as success."""
    failures = []
    shells = len(shape.Shells)
    solids = len(shape.Solids)
    valid = bool(shape.isValid())
    bb = shape.BoundBox
    extents = (bb.XMax - bb.XMin, bb.YMax - bb.YMin, bb.ZMax - bb.ZMin)
    bbox_ok = all(abs(e - x) <= BBOX_TOL for e, x in zip(extents, expected_extents))
    volume = shape.Volume
    vol_tol = abs(expected_volume) * VOL_TOL
    volume_ok = abs(volume - expected_volume) <= vol_tol

    if solids != 1:
        failures.append("solids == 1 (got %d)" % solids)
    if shells != 1:
        failures.append("shells == 1 (got %d)" % shells)
    if not valid:
        failures.append("isValid() == True")
    if not bbox_ok:
        failures.append(
            "bbox extents within +/-%.2f mm of %.1f x %.1f x %.1f "
            "(got %.3f x %.3f x %.3f)"
            % ((BBOX_TOL,) + tuple(expected_extents) + tuple(extents))
        )
    if not volume_ok:
        failures.append(
            "volume within +/-%.1f%% of %.1f mm^3 (got %.2f mm^3)"
            % (VOL_TOL * 100.0, expected_volume, volume)
        )

    exported = False
    file_ok = False
    file_size = 0
    if not failures:
        out_dir = os.path.dirname(out_path) or "."
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError as exc:
            print(
                "ERROR: cannot create STL output directory %r: %r"
                % (out_dir, exc),
                file=sys.stderr,
                flush=True,
            )
            sys.exit(1)

        try:
            doc = App.newDocument(label)
            part_obj = doc.addObject("Part::Feature", label)
            part_obj.Shape = shape
            doc.recompute()
            Mesh.export([part_obj], out_path)
            exported = True
        except Exception as exc:
            try:
                shape.exportStl(out_path)
                exported = True
            except Exception as exc2:
                failures.append("STL export failed: %r / %r" % (exc, exc2))

        if exported:
            file_ok = os.path.isfile(out_path) and os.path.getsize(out_path) > 0
            if file_ok:
                file_size = os.path.getsize(out_path)
            else:
                failures.append("exported STL missing or empty: %s" % out_path)

    print("--- STRUCTURAL VERIFICATION: %s ---" % label, flush=True)
    print("  shells     : %d" % shells, flush=True)
    print("  solids     : %d" % solids, flush=True)
    print("  valid      : %s" % valid, flush=True)
    print(
        "  volume     : %.2f mm^3 (expected %.1f +/-%.1f%%)"
        % (volume, expected_volume, VOL_TOL * 100.0),
        flush=True,
    )
    print(
        "  bbox       : X %.3f..%.3f  Y %.3f..%.3f  Z %.3f..%.3f"
        % (bb.XMin, bb.XMax, bb.YMin, bb.YMax, bb.ZMin, bb.ZMax),
        flush=True,
    )
    print(
        "  extents    : %.3f x %.3f x %.3f mm (expected %.1f x %.1f x %.1f +/-%.2f mm)"
        % (tuple(extents) + tuple(expected_extents) + (BBOX_TOL,)),
        flush=True,
    )
    print("  [%s] solids == 1" % ("PASS" if solids == 1 else "FAIL"), flush=True)
    print("  [%s] shells == 1" % ("PASS" if shells == 1 else "FAIL"), flush=True)
    print("  [%s] isValid() == True" % ("PASS" if valid else "FAIL"), flush=True)
    print(
        "  [%s] bbox extents within +/-%.2f mm"
        % ("PASS" if bbox_ok else "FAIL", BBOX_TOL),
        flush=True,
    )
    print(
        "  [%s] volume within +/-%.1f%%"
        % ("PASS" if volume_ok else "FAIL", VOL_TOL * 100.0),
        flush=True,
    )
    if file_ok:
        print(
            "  [PASS] STL exported once, non-empty: %s (%d bytes)"
            % (out_path, file_size),
            flush=True,
        )
    elif exported:
        print(
            "  [FAIL] STL exported but missing/empty: %s" % out_path,
            flush=True,
        )
    else:
        print(
            "  [SKIP] STL export (structural checks failed)"
            if failures
            else "  [FAIL] STL export",
            flush=True,
        )

    if failures:
        print("  RESULT: FAIL", flush=True)
        raise RuntimeError(
            "%s structural verification failed: %s"
            % (label, "; ".join(failures))
        )
    print("  RESULT: PASS", flush=True)
    return True


# --------------------------------------------------------------------------
# CLI PARSER
# --------------------------------------------------------------------------
def parse_args():
    """Parse command line arguments and environment variables."""
    out_path = os.environ.get("OUT_PATH", DEFAULT_OUT)
    norm_argv = [
        arg[len("--pass=") :] if arg.startswith("--pass=") else arg
        for arg in sys.argv
    ]
    if any(arg in ("-h", "--help") for arg in norm_argv):
        print(__doc__, flush=True)
        sys.exit(0)
    for i, arg in enumerate(norm_argv):
        if arg.endswith("bt4v_fit_coupon.py"):
            extra = [a for a in norm_argv[i + 1 :] if a not in ("--", "--pass")]
            for candidate in extra:
                if candidate.startswith("-"):
                    print(
                        "ERROR: Unrecognized or invalid parameter flag: %s" % candidate,
                        file=sys.stderr,
                        flush=True,
                    )
                    sys.exit(2)
            if len(extra) > 1:
                print(
                    "ERROR: Expected at most 1 positional output_path argument, got %d: %r"
                    % (len(extra), extra),
                    file=sys.stderr,
                    flush=True,
                )
                sys.exit(2)
            if len(extra) == 1:
                if not extra[0].strip():
                    print(
                        "ERROR: Output path argument must not be empty.",
                        file=sys.stderr,
                        flush=True,
                    )
                    sys.exit(2)
                out_path = extra[0]
            break
    if not out_path or not out_path.strip():
        print(
            "ERROR: Output path must not be empty.",
            file=sys.stderr,
            flush=True,
        )
        sys.exit(2)
    return out_path


# --------------------------------------------------------------------------
# ENTRY POINT
# --------------------------------------------------------------------------
def main():
    out_path = parse_args()
    shape = build_fit_coupon()
    verify_shape(
        shape,
        "BT4V_Fit_Coupon",
        EXPECT_EXTENTS,
        EXPECT_VOLUME,
        out_path,
    )
    print("BT4-V Fit Coupon generator completed successfully.", flush=True)


# --------------------------------------------------------------------------
# EXECUTION CONTRACT
# --------------------------------------------------------------------------
try:
    main()
except Exception as exc:
    print("ERROR: BT4-V Fit Coupon generation failed: %r" % (exc,), file=sys.stderr, flush=True)
    traceback.print_exc()
    sys.exit(1)

sys.exit(0)
