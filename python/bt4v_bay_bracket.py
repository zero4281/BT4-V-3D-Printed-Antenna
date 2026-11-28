"""
BT4-V 3D Printed Antenna — Whisker Bay Bracket Generator (v0.4.0)

Generates the whisker mounting bracket used at each of the four bays
(Bays 1, 2, 3, and 4) along the modular vertical spine, exported as
'stl/BT4V_Bay_Bracket.stl'. Quantity required: 4.

Technical Specifications:
- Requirements Baseline: Requirements.md §6, §16.3
- Body Dimensions / Extents: 50.0 mm (X) x 18.0 mm (Y) x 40.0 mm (Z) (tol +/-0.1 mm)
  * Active body height: 30.0 mm (Z: 0.0 to 30.0 mm) with whisker apex centered
    symmetrically at Z = 15.0 mm (+ 10.0 mm tenon = 40.0 mm total Z).
- Nominal Volume: 19,000 mm^3 (+/-2% -> acceptable range: 18,620 – 19,380 mm^3)
- Solid & Shell Count: Exactly 1 valid solid and 1 shell
  (len(shape.Solids) == 1, len(shape.Shells) == 1, shape.isValid() == True)

Mechanical & RF Features:
- Tangent-Offset Apex Clamping: Decouples 25.0 mm vertical phase-line pitch (X = +/-12.5 mm)
  from 19.0 mm M4 clamping bolt pitch (2 x Ø4.3 mm M4 through-holes at X = +/-9.5 mm,
  Z = 15.0 mm with rear 7.2 mm AF x 3.5 mm deep captured hex nut pockets).
- Stepped Phase Channels & Rounded Apex Wrap Seats: Front 3.2 x 3.0 mm vertical phase
  grooves at X = +/-12.5 mm step up to 1.5 mm deep across Z = 10.0..20.0 mm, merging
  with rounded 1.5 mm-deep bare-copper apex wrap seats around X = +/-9.5 mm under Ø9.0 mm
  M4 clamping washers.
- Dual Flare Guide & Aligned Wing Sockets: Rounded apex seats transition into dual-angle
  32.5° (UHF Bays 2 & 3) and 25.5° (VHF Bays 1 & 4) 3.2 x 3.0 mm whisker channels
  aligned with 4 lateral 4.2 x 6.2 x 4.2 mm backing-strut wing sockets.
- Modular Spine Interlock (M3) & Coax Strain Relief: Standardized +Z male tenon
  (12.0 x 8.0 x 10.0 mm) with Ø3.3 mm M3 hole at Z = 35.0 mm, -Z female mortise
  (12.0 x 8.0 x 10.0 mm) with Ø3.3 mm M3 hole and rear -Y 5.7 mm AF x 2.8 mm M3 hex nut
  pocket at Z = 5.0 mm, plus a central 5.0 x 2.2 mm zip-tie slot at X = 0, Z = 23.0 mm.

Run headless:
    /snap/bin/freecad.cmd python/bt4v_bay_bracket.py
or:
    freecadcmd python/bt4v_bay_bracket.py
"""

import math
import os
import sys
import traceback

import FreeCAD as App
import Mesh
import Part

# --------------------------------------------------------------------------
# VERIFICATION BASELINES & TOLERANCES (Requirements.md §6.3, §16.3)
# --------------------------------------------------------------------------
EXPECT_EXTENTS = (50.0, 18.0, 40.0)  # mm: X, Y, Z extents
EXPECT_VOLUME = 19000.0  # mm^3: nominal volume
BBOX_TOL = 0.1  # mm: per-axis bounding-box extent tolerance
VOL_TOL = 0.02  # +/- fraction of expected volume (2%)

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DEFAULT_OUT = os.path.join(PROJECT_ROOT, "stl", "BT4V_Bay_Bracket.stl")

# --------------------------------------------------------------------------
# PARAMETERS (mm)
# --------------------------------------------------------------------------
# Outer body envelope
BODY_X = 50.0  # Total width (X: -25.0 to +25.0)
BODY_Y = 18.0  # Total depth (Y: -9.0 to +9.0)
BODY_Z = 30.0  # Main body height (Z: 0.0 to 30.0)

# Spine interlock joints (M3 hardware baseline)
TENON_W = 12.0  # Male tenon width in X
TENON_D = 8.0  # Male tenon depth in Y
TENON_H = 10.0  # Male tenon height in Z (protrudes Z: 30.0 to 40.0)

MORTISE_W = 12.0  # Female mortise socket width in X
MORTISE_D = 8.0  # Female mortise socket depth in Y
MORTISE_H = 10.0  # Female mortise socket depth in Z (recess Z: 0.0 to 10.0)

M3_HOLE_D = 3.3  # M3 cross-bolt clearance hole diameter
M3_TOP_Z = 35.0  # Top tenon M3 hole center Z (5.0 mm above shoulder Z = 30.0)
M3_BOT_Z = 5.0  # Bottom mortise M3 hole center Z (5.0 mm above bottom face Z = 0.0)
M3_HEX_AF = 5.7  # M3 captured hex nut pocket across flats
M3_HEX_DEPTH = 2.8  # M3 captured hex nut pocket depth on rear -Y face (Y: -9.0 to -6.2)

# Decoupled phase line channels (25.0 mm pitch) and tangent-offset M4 bolts (19.0 mm pitch)
WIRE_PITCH = 25.0  # Straight-through vertical phase line spacing (X = -12.5, +12.5)
BOLT_PITCH = 19.0  # Tangent-offset M4 clamping bolt spacing (X = -9.5, +9.5)
TERM_Z = 15.0  # Symmetric vertical center of active 30.0 mm body (Z = 15.0 mm)
SADDLE_HALF_Z = 5.0  # Stepped 1.5 mm bare-copper clamping window Z = 10.0..20.0 mm
M4_HOLE_D = 4.3  # M4 clearance hole diameter
HEX_AF = 7.2  # M4 hex nut pocket across flats (0.2 mm clearance)
HEX_DEPTH = 3.5  # M4 captured hex nut pocket depth
WIRE_CH_W = 3.2  # Phase line and whisker channel width (12 AWG THHN clearance)
WIRE_CH_D = 3.0  # Full insulated wire channel depth (Y: +6.0 to +9.0)
SADDLE_D = 1.5  # Stepped bare-copper clamping saddle & apex wrap depth (Y: +7.5 to +9.0)

# Whisker flare guide parameters
FLARE_UHF_DEG = 32.5  # UHF included flare angle (tip-to-tip)
FLARE_VHF_DEG = 25.5  # VHF included flare angle (tip-to-tip)
APEX_ROUND_R = 4.5  # Rounded 1.5 mm-deep bare-copper wrap seat radius around X = +/-9.5 mm

# Central coaxial / harness strain-relief zip-tie pass-through slot
ZIPTIE_W = 5.0  # Zip-tie slot width in X
ZIPTIE_H = 2.2  # Zip-tie slot height in Z
ZIPTIE_Z = 23.0  # Zip-tie slot center Z (Z: 21.9..24.1 mm)

# Support mounting sockets on lateral wings (upper & lower arm stations aligned with whisker exits)
SUPP_SLOT_W = 4.2  # Depth of support mounting socket in X
SUPP_SLOT_Y = 6.2  # Width of support mounting socket in Y
SUPP_SLOT_H = 4.2  # Height of each support mounting socket in Z
SUPP_Z_OFF = 4.0  # Aligned with dual-angle whisker exit midpoint at |X| = 25.0 mm (Z = 11.0, 19.0)

# Weight relief / calibration rear pockets
REAR_CENTER_W = 8.0  # Central rear pocket width in X (between M4 nut bosses)
REAR_CENTER_Z0 = 11.5  # Above mortise ceiling
REAR_CENTER_ZH = 9.0  # Below zip-tie slot (Z: 11.5 to 20.5 mm)
REAR_CENTER_D = 1.0  # Depth into rear -Y face

REAR_WING_X0 = 14.5  # Rear wing pocket inner |X| (clear of M4 nut pocket at |X| <= 13.1)
REAR_WING_W = 5.0  # Rear wing pocket width in X (|X| = 14.5..19.5, clear of wing socket at 20.8)
REAR_WING_Z0 = 8.75  # Rear wing pocket lower Z (above Z = 5.0 shoulder)
REAR_WING_ZH = 12.5  # Rear wing pocket height in Z (Z: 8.75..21.25, below Z = 25.0 shoulder)
REAR_WING_D = 0.5  # Rear wing pocket depth into rear -Y face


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


def make_angled_channel(apex_x, apex_z, sign_x, angle_deg, width, length, y_start, y_depth):
    """Create an angled channel cutter prism in X-Z plane extruded along Y."""
    theta = math.radians(angle_deg)
    u_x = sign_x * math.cos(abs(theta))
    u_z = math.sin(theta)

    # Normal vector rotated 90 degrees CCW in X-Z
    n_x = -u_z
    n_z = u_x
    hw = width / 2.0

    p1 = App.Vector(apex_x - hw * n_x, y_start, apex_z - hw * n_z)
    p2 = App.Vector(apex_x + hw * n_x, y_start, apex_z + hw * n_z)
    p3 = App.Vector(apex_x + length * u_x + hw * n_x, y_start, apex_z + length * u_z + hw * n_z)
    p4 = App.Vector(apex_x + length * u_x - hw * n_x, y_start, apex_z + length * u_z - hw * n_z)

    poly = Part.makePolygon([p1, p2, p3, p4, p1])
    face = Part.Face(poly)
    return face.extrude(App.Vector(0.0, y_depth, 0.0))


# --------------------------------------------------------------------------
# MODEL BUILDER
# --------------------------------------------------------------------------
def build_bay_bracket():
    """Build the Whisker Bay Bracket solid model conforming to BT4-V v0.4.0 specifications."""
    # 1. Base body block (50.0 x 18.0 x 30.0 mm)
    base = Part.makeBox(BODY_X, BODY_Y, BODY_Z)
    base.translate(App.Vector(-BODY_X / 2.0, -BODY_Y / 2.0, 0.0))

    # 2. Male tenon joint at +Z end (12.0 x 8.0 x 10.0 mm, Z: 30.0 to 40.0)
    tenon = Part.makeBox(TENON_W, TENON_D, TENON_H)
    tenon.translate(App.Vector(-TENON_W / 2.0, -TENON_D / 2.0, BODY_Z))
    solid = base.fuse(tenon)

    cutters = []

    # 3. Female mortise socket at -Z end (12.0 x 8.0 x 10.0 mm, Z: 0.0 to 10.0)
    mortise = Part.makeBox(MORTISE_W, MORTISE_D, MORTISE_H + 0.5)
    mortise.translate(App.Vector(-MORTISE_W / 2.0, -MORTISE_D / 2.0, -0.5))
    cutters.append(mortise)

    # 4. Standard Ø3.3 mm M3 cross-bolt holes through Y + rear -Y M3 hex nut pocket
    top_m3 = Part.makeCylinder(
        M3_HOLE_D / 2.0, BODY_Y + 4.0, App.Vector(0.0, -BODY_Y / 2.0 - 2.0, M3_TOP_Z), App.Vector(0.0, 1.0, 0.0)
    )
    cutters.append(top_m3)
    bot_m3 = Part.makeCylinder(
        M3_HOLE_D / 2.0, BODY_Y + 4.0, App.Vector(0.0, -BODY_Y / 2.0 - 2.0, M3_BOT_Z), App.Vector(0.0, 1.0, 0.0)
    )
    cutters.append(bot_m3)

    m3_nut = hex_prism(M3_HEX_AF, M3_HEX_DEPTH + 0.5, flat_z=True)
    m3_nut.rotate(App.Vector(0.0, 0.0, 0.0), App.Vector(1.0, 0.0, 0.0), 90.0)
    m3_nut.translate(App.Vector(0.0, -BODY_Y / 2.0 + M3_HEX_DEPTH, M3_BOT_Z))
    cutters.append(m3_nut)

    # 5. Stepped vertical phase line channels on front face at X = +/-12.5 mm
    #    3.0 mm deep outside Z = 10.0..20.0 mm; stepping to 1.5 mm deep across Z = 10.0..20.0 mm
    saddle_y0 = BODY_Y / 2.0 - SADDLE_D
    saddle_yd = SADDLE_D + 1.0
    wire_y0 = BODY_Y / 2.0 - WIRE_CH_D
    wire_yd = WIRE_CH_D + 1.0
    saddle_z0 = TERM_Z - SADDLE_HALF_Z
    saddle_z1 = TERM_Z + SADDLE_HALF_Z

    for sign in (-1.0, 1.0):
        wx0 = sign * (WIRE_PITCH / 2.0) - WIRE_CH_W / 2.0
        cutters.append(Part.makeBox(WIRE_CH_W, saddle_yd, BODY_Z + 2.0, App.Vector(wx0, saddle_y0, -1.0)))
        cutters.append(Part.makeBox(WIRE_CH_W, wire_yd, saddle_z0 + 1.0, App.Vector(wx0, wire_y0, -1.0)))
        cutters.append(
            Part.makeBox(WIRE_CH_W, wire_yd, (BODY_Z - saddle_z1) + 1.0, App.Vector(wx0, wire_y0, saddle_z1))
        )

    # 6. Tangent-offset M4 clearance holes (Ø4.3 mm) & rear 7.2 mm AF x 3.5 mm nut pockets at X = +/-9.5 mm
    for sign in (-1.0, 1.0):
        bx = sign * (BOLT_PITCH / 2.0)
        cutters.append(
            Part.makeCylinder(
                M4_HOLE_D / 2.0,
                BODY_Y + 4.0,
                App.Vector(bx, -BODY_Y / 2.0 - 2.0, TERM_Z),
                App.Vector(0.0, 1.0, 0.0),
            )
        )
        hex_p = hex_prism(HEX_AF, HEX_DEPTH + 0.5, flat_z=False)
        hex_p.rotate(App.Vector(0.0, 0.0, 0.0), App.Vector(1.0, 0.0, 0.0), 90.0)
        hex_p.translate(App.Vector(bx, -BODY_Y / 2.0 + HEX_DEPTH, TERM_Z))
        cutters.append(hex_p)

    # 7. Rounded 1.5 mm-deep bare-copper apex wrap seats around X = +/-9.5 mm, Z = 15.0 mm
    for sign in (-1.0, 1.0):
        bx = sign * (BOLT_PITCH / 2.0)
        cutters.append(
            Part.makeCylinder(
                APEX_ROUND_R,
                saddle_yd,
                App.Vector(bx, saddle_y0, TERM_Z),
                App.Vector(0.0, 1.0, 0.0),
            )
        )

    # 8. Dual-angle whisker channels (32.5° UHF -> +/-16.25°, 25.5° VHF -> +/-12.75°)
    #    1.5 mm deep from apex seat (X = +/-9.5) across clamping zone, transitioning to
    #    full 3.0 mm depth outboard of the X = +/-12.5 phase channel (|X| >= 14.1 mm)
    theta_uhf = FLARE_UHF_DEG / 2.0
    theta_vhf = FLARE_VHF_DEG / 2.0
    ch_len = 18.0  # Extends from |X| = 9.5 past outer wing face |X| = 25.0
    wing_clip_x = WIRE_PITCH / 2.0 + WIRE_CH_W / 2.0  # 14.1 mm outer edge of phase groove

    for sign in (-1.0, 1.0):
        bx = sign * (BOLT_PITCH / 2.0)
        clip_box = Part.makeBox(
            BODY_X / 2.0 - wing_clip_x + 3.0,
            BODY_Y + 4.0,
            BODY_Z + 4.0,
            App.Vector(
                wing_clip_x if sign > 0 else -(BODY_X / 2.0 + 3.0),
                -BODY_Y / 2.0 - 2.0,
                -2.0,
            ),
        )
        for ang in (theta_uhf, theta_vhf, -theta_vhf, -theta_uhf):
            # Shallow 1.5 mm bare-copper transition across clamping zone
            cutters.append(make_angled_channel(bx, TERM_Z, sign, ang, WIRE_CH_W, ch_len, saddle_y0, saddle_yd))
            # Full 3.0 mm whisker retention channel outboard of |X| = 14.1 mm
            deep_ch = make_angled_channel(bx, TERM_Z, sign, ang, WIRE_CH_W, ch_len, wire_y0, wire_yd)
            cutters.append(deep_ch.common(clip_box))

    # 9. Central coaxial / harness zip-tie pass-through slot (5.0 x 2.2 mm at X = 0, Z = 23.0 mm)
    cutters.append(
        Part.makeBox(
            ZIPTIE_W,
            BODY_Y + 4.0,
            ZIPTIE_H,
            App.Vector(-ZIPTIE_W / 2.0, -BODY_Y / 2.0 - 2.0, ZIPTIE_Z - ZIPTIE_H / 2.0),
        )
    )

    # 10. Top shoulder transitions from 50 mm wing width to 20 mm central spine (Z: 25.0 to 30.0 mm)
    cutters.append(Part.makeBox(16.0, BODY_Y + 4.0, 6.0, App.Vector(-26.0, -BODY_Y / 2.0 - 2.0, 25.0)))
    cutters.append(Part.makeBox(16.0, BODY_Y + 4.0, 6.0, App.Vector(10.0, -BODY_Y / 2.0 - 2.0, 25.0)))

    # 11. Bottom shoulder transitions outside 20 mm central spine (Z: 0.0 to 5.0 mm)
    cutters.append(Part.makeBox(16.0, BODY_Y + 4.0, 6.0, App.Vector(-26.0, -BODY_Y / 2.0 - 2.0, -1.0)))
    cutters.append(Part.makeBox(16.0, BODY_Y + 4.0, 6.0, App.Vector(10.0, -BODY_Y / 2.0 - 2.0, -1.0)))

    # 12. Calibrated rear -Y lightening pockets
    cutters.append(
        Part.makeBox(
            REAR_CENTER_W,
            REAR_CENTER_D + 0.5,
            REAR_CENTER_ZH,
            App.Vector(-REAR_CENTER_W / 2.0, -BODY_Y / 2.0 - 0.5, REAR_CENTER_Z0),
        )
    )
    for sign in (-1.0, 1.0):
        wx0 = sign * REAR_WING_X0 if sign > 0 else -REAR_WING_X0 - REAR_WING_W
        cutters.append(
            Part.makeBox(
                REAR_WING_W,
                REAR_WING_D + 0.5,
                REAR_WING_ZH,
                App.Vector(wx0, -BODY_Y / 2.0 - 0.5, REAR_WING_Z0),
            )
        )

    # 13. Upper and lower backing-strut root sockets on +/-X lateral wings (4 sockets total)
    #     Centered at Z = 15.0 +/- 4.0 mm, aligned with the whisker exit stations at |X| = 25.0 mm
    for z_off in (-SUPP_Z_OFF, SUPP_Z_OFF):
        zc = TERM_Z + z_off
        supp_l = Part.makeBox(
            SUPP_SLOT_W + 0.1,
            SUPP_SLOT_Y,
            SUPP_SLOT_H,
            App.Vector(-BODY_X / 2.0 - 0.1, -SUPP_SLOT_Y / 2.0, zc - SUPP_SLOT_H / 2.0),
        )
        supp_r = Part.makeBox(
            SUPP_SLOT_W + 0.1,
            SUPP_SLOT_Y,
            SUPP_SLOT_H,
            App.Vector(BODY_X / 2.0 - SUPP_SLOT_W, -SUPP_SLOT_Y / 2.0, zc - SUPP_SLOT_H / 2.0),
        )
        cutters.append(supp_l)
        cutters.append(supp_r)

    # Apply all cuts
    for cutter in cutters:
        solid = solid.cut(cutter)

    return solid


# --------------------------------------------------------------------------
# STRUCTURAL VERIFICATION CONTRACT (Requirements.md §16.3)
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
        if arg.endswith("bt4v_bay_bracket.py"):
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
    shape = build_bay_bracket()
    verify_shape(
        shape,
        "BT4V_Bay_Bracket",
        EXPECT_EXTENTS,
        EXPECT_VOLUME,
        out_path,
    )
    print("BT4-V Whisker Bay Bracket generator completed successfully.", flush=True)


# --------------------------------------------------------------------------
# EXECUTION CONTRACT
# --------------------------------------------------------------------------
try:
    main()
except Exception as exc:
    print("ERROR: BT4-V Whisker Bay Bracket generation failed: %r" % (exc,), file=sys.stderr, flush=True)
    traceback.print_exc()
    sys.exit(1)

sys.exit(0)
