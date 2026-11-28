"""
BT4-V 3D Printed Antenna — Center Feed Hub Generator (v0.4.0)

Generates the slimmed central structural and electrical feed hub located directly
between Bay 2 and Bay 3 of the modular vertical spine, exported as
'stl/BT4V_Center_Feed.stl'. Quantity required: 1.

Technical Specifications:
- Requirements Baseline: Requirements.md §5, §16.3
- Plan Baseline: Plan.md §1.2(1), §2.2, §3.1, §4
- Body Dimensions / Extents: 40.0 mm (X) x 18.0 mm (Y) x 85.0 mm (Z) (tol +/-0.1 mm)
  * Active length: 75.0 mm between shoulder stops (+ 10.0 mm tenon = 85.0 mm total Z),
    yielding an exact 105.0 mm center-to-center bay pitch between Bay 2 and Bay 3
    (15.0 + 75.0 + 15.0 = 105.0 mm).
- Target Volume: 24,000 mm^3 (+/-2% -> acceptable range: 23,520 – 24,480 mm^3)
- Solid & Shell Count: Exactly 1 valid solid and 1 shell
  (len(shape.Solids) == 1, len(shape.Shells) == 1, shape.isValid() == True)

Mechanical & RF Features:
- Free-Hanging Balun Architecture: Slim 18.0 mm Y body depth with no recessed balun
  housing pocket; commercial RCA VH101R 4:1 matching transformer (20.5 mm max cone OD)
  clamps via fork lugs onto the front M4 terminal posts and hangs freely on +Y.
- Tangent-Offset M4 Feed Terminals: 2 x M4 clearance through-holes (Ø4.3 mm) at
  X = +/-9.5 mm (19.0 mm pitch), Z = 37.5 mm (exact electrical midpoint) with rear
  captured hex nut pockets (7.2 mm across flats x 3.5 mm deep) across full 18.0 mm Y depth.
- Phase Channels & Stepped 1.5 mm Saddles: Continuous 3.2 mm wide x 3.0 mm deep front
  vertical wire channels at 25.0 mm pitch (X = +/-12.5 mm) for 3.0 mm OD 12 AWG THHN
  wire, stepping up to 1.5 mm deep across Z = 32.5..42.5 mm for stripped 2.05 mm bare
  copper clamping under Ø9.0 mm M4 washers.
- Spine Interlock Joints (M3): Standardized +Z male tenon (12.0 x 8.0 x 10.0 mm,
  Z: 75.0..85.0) with Ø3.3 mm M3 cross-bolt hole at Z = 80.0 mm, and -Z female mortise
  (12.0 x 8.0 x 10.0 mm, Z: 0.0..10.0) with Ø3.3 mm M3 through-hole and rear -Y
  captured M3 hex nut pocket (5.7 mm AF x 2.8 mm deep) at Z = 5.0 mm.
- Coaxial Strain Relief: Integrated 5.0 x 2.2 mm zip-tie pass-through slot in the lower
  spine web (Z = 16.0 mm center) for anchoring the free-hanging balun's RG6 coax lead.
- Profile Shaping: 30.0 mm upper/lower spine transition shoulders and flanged I-beam
  lightening pockets maintaining full 18.0 mm Y depth around the bottom mortise and
  central M4 bosses.

Run headless:
    /snap/bin/freecad.cmd python/bt4v_center_feed.py
or:
    freecadcmd python/bt4v_center_feed.py
"""

import math
import os
import sys
import traceback

import FreeCAD as App
import Mesh
import Part

# --------------------------------------------------------------------------
# VERIFICATION BASELINES & TOLERANCES (Requirements.md §5.3, §16.3)
# --------------------------------------------------------------------------
EXPECT_EXTENTS = (40.0, 18.0, 85.0)  # mm: X, Y, Z extents (75 mm active + 10 mm tenon)
EXPECT_VOLUME = 24000.0  # mm^3: nominal volume
BBOX_TOL = 0.1  # mm: per-axis bounding-box extent tolerance
VOL_TOL = 0.02  # +/- fraction of expected volume (2%)

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DEFAULT_OUT = os.path.join(PROJECT_ROOT, "stl", "BT4V_Center_Feed.stl")

# --------------------------------------------------------------------------
# PARAMETERS (mm)
# --------------------------------------------------------------------------
# Outer body envelope
BODY_X = 40.0  # Central hub width (X: -20.0 to +20.0)
BODY_Y = 18.0  # Slimmed central hub depth (Y: -9.0 to +9.0)
BODY_Z = 75.0  # Active body height between Bay 2 and Bay 3 shoulders (Z: 0.0 to 75.0)
SPINE_X = 30.0  # Upper/lower spine transition shoulder width (|X| <= 15.0)

# Spine interlock joints (M3 hardware baseline)
TENON_W = 12.0  # Male tenon width in X
TENON_D = 8.0  # Male tenon depth in Y
TENON_H = 10.0  # Male tenon height in Z (protrudes Z: 75.0 to 85.0)

MORTISE_W = 12.0  # Female mortise socket width in X
MORTISE_D = 8.0  # Female mortise socket depth in Y
MORTISE_H = 10.0  # Female mortise socket depth in Z (recess Z: 0.0 to 10.0)

M3_HOLE_D = 3.3  # M3 cross-bolt clearance hole diameter
M3_TOP_Z = 80.0  # Top tenon M3 hole center Z (5.0 mm above shoulder Z = 75.0)
M3_BOT_Z = 5.0  # Bottom mortise M3 hole center Z (5.0 mm above bottom face Z = 0.0)
M3_HEX_AF = 5.7  # M3 captured hex nut pocket across flats
M3_HEX_DEPTH = 2.8  # M3 captured hex nut pocket depth on rear -Y face (Y: -9.0 to -6.2)

# Phase line channels, stepped 1.5 mm saddles, and tangent-offset M4 terminal posts
WIRE_PITCH = 25.0  # Straight-through phase line spacing (X = -12.5, +12.5)
BOLT_PITCH = 19.0  # Tangent-offset M4 terminal bolt spacing (X = -9.5, +9.5)
TERM_Z = 37.5  # Exact electrical midpoint (Z = 37.5 mm of 75.0 mm active body)
SADDLE_HALF_Z = 5.0  # Stripped copper window Z = 32.5..42.5 mm (10.0 mm span)
WIRE_CH_W = 3.2  # Phase line channel width (3.0 mm OD THHN + 0.2 mm clearance)
WIRE_CH_D = 3.0  # Full insulated THHN channel depth (Y: +6.0 to +9.0)
SADDLE_D = 1.5  # Stepped clamping saddle depth (Y: +7.5 to +9.0 for 2.05 mm bare Cu)

M4_HOLE_D = 4.3  # M4 clearance hole diameter
HEX_AF = 7.2  # M4 hex nut pocket across flats
HEX_DEPTH = 3.5  # M4 captured hex nut pocket depth (Y: -9.0 to -5.5)

# Coaxial strain relief (lower spine web)
ZIPTIE_W = 5.0  # Zip-tie pass-through slot width in X
ZIPTIE_H = 2.2  # Zip-tie pass-through slot height in Z
ZIPTIE_Z = 16.0  # Zip-tie slot center Z (Z: 14.9..17.1 mm, clear of Z: 0..10 mortise)

# Flanged I-beam profile shaping and volume calibration
HUB_Z0 = 30.0  # Central 40 mm hub lower shoulder Z (exact 30.0 mm lower spine shoulder)
HUB_Z1 = 45.0  # Central 40 mm hub upper shoulder Z (exact 30.0 mm upper spine shoulder)
FLANGE_REAR = 1.8  # Rear -Y I-beam flange thickness (Y: -9.0 to -7.2)
FLANGE_FRONT = 4.2  # Front +Y I-beam flange thickness (Y: +4.8 to +9.0; 1.2 mm behind groove)
WEB_HALF_UPPER = 1.5  # Central web half-thickness in upper I-beam bay
WEB_HALF_ZIP = 3.7  # Central web half-thickness flanking zip-tie tunnel
POCKET_TOP_Z1 = 73.5  # Upper I-beam bay top Z (leaves solid shoulder under tenon)


# --------------------------------------------------------------------------
# GEOMETRY HELPERS
# --------------------------------------------------------------------------
def hex_prism(across_flats, height, flat_z=False):
    """Generate a regular hexagonal prism aligned along Z.
    When rotated +90 deg around X (aligning extrusion along -Y), flat_z=True
    orients flat horizontal top/bottom edges perpendicular to the Z axis."""
    r = across_flats / math.sqrt(3.0)
    offset_deg = 0.0 if flat_z else 30.0
    pts = []
    for i in range(6):
        angle = math.radians(60.0 * i + offset_deg)
        pts.append(App.Vector(r * math.cos(angle), r * math.sin(angle), 0.0))
    pts.append(pts[0])
    face = Part.Face(Part.makePolygon(pts))
    return face.extrude(App.Vector(0.0, 0.0, height))


# --------------------------------------------------------------------------
# MODEL BUILDER
# --------------------------------------------------------------------------
def build_center_feed():
    """Build the Center Feed Hub solid model conforming to BT4-V v0.4.0 specifications."""
    # 1. Base body block (40.0 x 18.0 x 75.0 mm)
    base = Part.makeBox(BODY_X, BODY_Y, BODY_Z)
    base.translate(App.Vector(-BODY_X / 2.0, -BODY_Y / 2.0, 0.0))

    # 2. Male tenon joint at +Z end (12.0 x 8.0 x 10.0 mm, Z: 75.0 to 85.0)
    tenon = Part.makeBox(TENON_W, TENON_D, TENON_H)
    tenon.translate(App.Vector(-TENON_W / 2.0, -TENON_D / 2.0, BODY_Z))
    solid = base.fuse(tenon)

    cutters = []

    # 3. Female mortise socket at -Z end (12.0 x 8.0 x 10.0 mm, Z: 0.0 to 10.0)
    mortise = Part.makeBox(MORTISE_W, MORTISE_D, MORTISE_H + 0.5)
    mortise.translate(App.Vector(-MORTISE_W / 2.0, -MORTISE_D / 2.0, -0.5))
    cutters.append(mortise)

    # 4. Spine interlock M3 (Ø3.3 mm) cross-bolt holes + rear -Y M3 hex nut pocket
    top_m3 = Part.makeCylinder(
        M3_HOLE_D / 2.0,
        BODY_Y + 4.0,
        App.Vector(0.0, -BODY_Y / 2.0 - 2.0, M3_TOP_Z),
        App.Vector(0.0, 1.0, 0.0),
    )
    bot_m3 = Part.makeCylinder(
        M3_HOLE_D / 2.0,
        BODY_Y + 4.0,
        App.Vector(0.0, -BODY_Y / 2.0 - 2.0, M3_BOT_Z),
        App.Vector(0.0, 1.0, 0.0),
    )
    cutters.append(top_m3)
    cutters.append(bot_m3)

    m3_nut = hex_prism(M3_HEX_AF, M3_HEX_DEPTH + 0.5, flat_z=True)
    m3_nut.rotate(App.Vector(0.0, 0.0, 0.0), App.Vector(1.0, 0.0, 0.0), 90.0)
    m3_nut.translate(App.Vector(0.0, -BODY_Y / 2.0 + M3_HEX_DEPTH, M3_BOT_Z))
    cutters.append(m3_nut)

    # 5. Front +Y vertical phase channels (X = +/-12.5 mm) with stepped 1.5 mm saddles
    #    Full active span gets at least 1.5 mm saddle depth (Y: +7.5..+9.0);
    #    insulated regions outside Z = 32.5..42.5 mm deepen to 3.0 mm (Y: +6.0..+9.0).
    saddle_z0 = TERM_Z - SADDLE_HALF_Z
    saddle_z1 = TERM_Z + SADDLE_HALF_Z
    for sign in (-1.0, 1.0):
        wx0 = sign * (WIRE_PITCH / 2.0) - WIRE_CH_W / 2.0
        cutters.append(
            Part.makeBox(
                WIRE_CH_W,
                SADDLE_D + 1.0,
                BODY_Z + 2.0,
                App.Vector(wx0, BODY_Y / 2.0 - SADDLE_D, -1.0),
            )
        )
        cutters.append(
            Part.makeBox(
                WIRE_CH_W,
                WIRE_CH_D + 1.0,
                saddle_z0 + 1.0,
                App.Vector(wx0, BODY_Y / 2.0 - WIRE_CH_D, -1.0),
            )
        )
        cutters.append(
            Part.makeBox(
                WIRE_CH_W,
                WIRE_CH_D + 1.0,
                (BODY_Z - saddle_z1) + 1.0,
                App.Vector(wx0, BODY_Y / 2.0 - WIRE_CH_D, saddle_z1),
            )
        )

    # 6. Tangent-offset M4 clearance through-holes (Ø4.3 mm) at X = +/-9.5 mm, Z = 37.5 mm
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

    # 7. Lower-spine RG6 coaxial strain-relief zip-tie pass-through slot (5.0 x 2.2 mm)
    cutters.append(
        Part.makeBox(
            ZIPTIE_W,
            BODY_Y + 4.0,
            ZIPTIE_H,
            App.Vector(
                -ZIPTIE_W / 2.0,
                -BODY_Y / 2.0 - 2.0,
                ZIPTIE_Z - ZIPTIE_H / 2.0,
            ),
        )
    )

    # 8. Upper & lower spine transition shoulders narrowing 40.0 mm hub to 30.0 mm (|X| <= 15.0)
    shoulder_cut_x = (BODY_X - SPINE_X) / 2.0 + 1.0
    for sign in (-1.0, 1.0):
        sx0 = -BODY_X / 2.0 - 1.0 if sign < 0 else SPINE_X / 2.0
        # Lower shoulder (Z: 0.0 to HUB_Z0)
        cutters.append(
            Part.makeBox(
                shoulder_cut_x,
                BODY_Y + 2.0,
                HUB_Z0 + 1.0,
                App.Vector(sx0, -BODY_Y / 2.0 - 1.0, -1.0),
            )
        )
        # Upper shoulder (Z: HUB_Z1 to BODY_Z)
        cutters.append(
            Part.makeBox(
                shoulder_cut_x,
                BODY_Y + 2.0,
                (BODY_Z - HUB_Z1) + 1.0,
                App.Vector(sx0, -BODY_Y / 2.0 - 1.0, HUB_Z1),
            )
        )

    # 9. Flanged I-beam lightening pockets preserving full 18.0 mm Y depth around
    #    bottom mortise (Z: 0..11.5) and central M4 clamping bosses (Z: 31.5..43.5)
    pocket_y0 = -BODY_Y / 2.0 + FLANGE_REAR
    pocket_yh = BODY_Y - FLANGE_REAR - FLANGE_FRONT

    # 9a. Lower spine I-beam pockets flanking the zip-tie web (Z: 11.2 to 28.2 mm)
    low_z0 = 11.2
    low_zlen = (HUB_Z0 - 1.8) - low_z0
    low_pw = SPINE_X / 2.0 - WEB_HALF_ZIP + 0.5
    cutters.append(
        Part.makeBox(low_pw, pocket_yh, low_zlen, App.Vector(-SPINE_X / 2.0 - 0.5, pocket_y0, low_z0))
    )
    cutters.append(
        Part.makeBox(low_pw, pocket_yh, low_zlen, App.Vector(WEB_HALF_ZIP, pocket_y0, low_z0))
    )

    # 9b. Central hub outer wing I-beam pockets (|X| = 14.5..20.0, Z: HUB_Z0+1.8 to HUB_Z1-1.8)
    wing_z0 = HUB_Z0 + 1.8
    wing_zlen = (HUB_Z1 - 1.8) - wing_z0
    wing_pw = BODY_X / 2.0 - 14.5 + 0.5
    cutters.append(
        Part.makeBox(wing_pw, pocket_yh, wing_zlen, App.Vector(-BODY_X / 2.0 - 0.5, pocket_y0, wing_z0))
    )
    cutters.append(
        Part.makeBox(wing_pw, pocket_yh, wing_zlen, App.Vector(14.5, pocket_y0, wing_z0))
    )

    # 9c. Central hub inner web relief between M4 bosses (X: -4.2..+4.2, Z: 30.0..45.0)
    #     Rear & front web recesses leaving a 3.0 mm central spine web while preserving
    #     full 18.0 mm Y depth across the M4 bosses at |X| = 4.2..14.5 mm
    cutters.append(
        Part.makeBox(8.4, 8.0, 15.0, App.Vector(-4.2, -BODY_Y / 2.0 - 0.5, 30.0))
    )
    cutters.append(
        Part.makeBox(8.4, 8.0, 15.0, App.Vector(-4.2, BODY_Y / 2.0 - 7.5, 30.0))
    )

    # 9d. Upper spine I-beam pockets (Z: HUB_Z1 + 1.8 to POCKET_TOP_Z1)
    up_z0 = HUB_Z1 + 1.8
    up_zlen = POCKET_TOP_Z1 - up_z0
    up_pw = SPINE_X / 2.0 - WEB_HALF_UPPER + 0.5
    cutters.append(
        Part.makeBox(up_pw, pocket_yh, up_zlen, App.Vector(-SPINE_X / 2.0 - 0.5, pocket_y0, up_z0))
    )
    cutters.append(
        Part.makeBox(up_pw, pocket_yh, up_zlen, App.Vector(WEB_HALF_UPPER, pocket_y0, up_z0))
    )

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
        if arg.endswith("bt4v_center_feed.py"):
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
    shape = build_center_feed()
    verify_shape(
        shape,
        "BT4V_Center_Feed",
        EXPECT_EXTENTS,
        EXPECT_VOLUME,
        out_path,
    )
    print("BT4-V Center Feed Hub generator completed successfully.", flush=True)


# --------------------------------------------------------------------------
# EXECUTION CONTRACT
# --------------------------------------------------------------------------
try:
    main()
except Exception as exc:
    print("ERROR: BT4-V Center Feed Hub generation failed: %r" % (exc,), file=sys.stderr, flush=True)
    traceback.print_exc()
    sys.exit(1)

sys.exit(0)
