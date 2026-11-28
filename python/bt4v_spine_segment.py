"""
BT4-V 3D Printed Antenna — Spine Segment Generator (v0.4.0)

Generates the modular vertical spine strut that spaces adjacent bay brackets
at the exact 105.0 mm pitch (between Bay 1–2 and Bay 3–4), exported as
'stl/BT4V_Spine_Segment.stl'. Quantity required: 2.

Technical Specifications:
- Requirements Baseline: Requirements.md §7, §16.3
- Body Dimensions / Extents: 30.0 mm (X) x 14.0 mm (Y) x 85.0 mm (Z) (tol +/-0.1 mm)
  * Active length: 75.0 mm between shoulder stops (+ 10.0 mm tenon = 85.0 mm total Z),
    yielding an exact 105.0 mm center-to-center bay pitch when assembled with 30.0 mm
    active bay brackets (15.0 + 75.0 + 15.0 = 105.0 mm).
- Nominal Volume: 15,500 mm^3 (+/-2% -> acceptable range: 15,190 – 15,810 mm^3)
- Solid & Shell Count: Exactly 1 valid solid and 1 shell
  (len(shape.Solids) == 1, len(shape.Shells) == 1, shape.isValid() == True)

Mechanical & RF Features:
- Flanged I-Beam Profile: 30.0 mm (X) x 14.0 mm (Y) cross-section with continuous
  bending flanges and stiffening transverse ribs to minimize weight while preventing
  sag, droop, and wind-induced flutter.
- Straight-Through 25.0 mm Phase Line Grooves: 2 x parallel 3.2 mm x 3.0 mm wire guide
  channels spaced at the exact 25.0 mm center-to-center pitch (X = -12.5 and +12.5 mm)
  on the front face, matching the Bay Brackets, Center Feed Hub, and Phase Crossovers
  with zero wire jogging or impedance discontinuity.
- Mid-Span Crossover Clip Zone: Central 20.0 mm x 30.0 mm recessed waist at Z = 22.5
  to 52.5 mm allowing the Phase Crossover Spacer (`bt4v_phase_crossover.py`) to snap
  directly onto the spine segment.
- Modular Spine Interlock (M3): Standardized male tenon (+Z, 12.0 x 8.0 x 10.0 mm) with
  Ø3.3 mm M3 cross-bolt hole at Z = 80.0 mm, and female mortise (-Z, 12.0 x 8.0 x 10.0 mm)
  with Ø3.3 mm M3 through-hole and rear -Y captured M3 hex nut pocket (5.7 mm AF x 2.2 mm
  deep, Y: -7.0 to -4.8 mm) at Z = 5.0 mm.

Run headless:
    /snap/bin/freecad.cmd python/bt4v_spine_segment.py
or:
    freecadcmd python/bt4v_spine_segment.py
"""

import math
import os
import sys
import traceback

import FreeCAD as App
import Mesh
import Part

# --------------------------------------------------------------------------
# VERIFICATION BASELINES & TOLERANCES (Requirements.md §7.3, §16.3)
# --------------------------------------------------------------------------
EXPECT_EXTENTS = (30.0, 14.0, 85.0)  # mm: X, Y, Z extents (75 mm active + 10 mm tenon)
EXPECT_VOLUME = 15500.0  # mm^3: nominal volume
BBOX_TOL = 0.1  # mm: per-axis bounding-box extent tolerance
VOL_TOL = 0.02  # +/- fraction of expected volume (2%)

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DEFAULT_OUT = os.path.join(PROJECT_ROOT, "stl", "BT4V_Spine_Segment.stl")

# --------------------------------------------------------------------------
# PARAMETERS (mm)
# --------------------------------------------------------------------------
# Outer body envelope
BODY_X = 30.0  # Width (X: -15.0 to +15.0) supporting 25.0 mm phase-line pitch
BODY_Y = 14.0  # Depth (Y: -7.0 to +7.0)
BODY_Z = 75.0  # Active body length between shoulders (Z: 0.0 to 75.0)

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
M3_HEX_DEPTH = 2.2  # M3 captured hex nut pocket depth on rear -Y face (Y: -7.0 to -4.8)

# Wire retention / phase line guide grooves on front face (Y = +7.0 mm)
WIRE_CH_W = 3.2  # Wire channel width (12 AWG solid copper wire clearance)
WIRE_CH_D = 3.0  # Wire channel depth into front face (from Y = 7.0 inwards)
WIRE_PITCH = 25.0  # Exact 25.0 mm center-to-center groove pitch (X = -12.5 and +12.5)

# Crossover clip waist (20.0 mm wide across Z = 22.5..52.5 mm)
WAIST_X = 20.0
WAIST_Z0 = 22.5
WAIST_ZH = 30.0

# Flanged I-beam side pockets and transverse stiffening ribs
POCKET_Y_H = 8.6  # Pocket Y span (Y: -5.0 to +3.6; leaves 0.4 mm behind 3.0 mm wire groove)
POCKET_Y_0 = -5.0

# 4 lightening bays bounded by transverse ribs along active 75.0 mm strut
BAYS = [
    (11.2, 10.0),
    (23.7, 12.8),
    (38.5, 12.8),
    (53.8, 19.1),
]

WEB_THICK = 2.4  # Central I-beam web thickness in X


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


# --------------------------------------------------------------------------
# MODEL BUILDER
# --------------------------------------------------------------------------
def build_spine_segment():
    """Build the Spine Segment solid model conforming to BT4-V v0.4.0 specifications."""
    # 1. Base body block (30.0 x 14.0 x 75.0 mm, Z: 0.0 to 75.0)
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

    # 5. Wire retention / phase line guide grooves on front face (Y = +7.0 mm)
    # 3.2 mm wide x 3.0 mm deep parallel channels at 25.0 mm pitch along active length
    wire_y0 = BODY_Y / 2.0 - WIRE_CH_D
    wire_yd = WIRE_CH_D + 1.0
    wire_l = Part.makeBox(
        WIRE_CH_W,
        wire_yd,
        BODY_Z + 2.0,
        App.Vector(-WIRE_PITCH / 2.0 - WIRE_CH_W / 2.0, wire_y0, -1.0),
    )
    wire_r = Part.makeBox(
        WIRE_CH_W,
        wire_yd,
        BODY_Z + 2.0,
        App.Vector(WIRE_PITCH / 2.0 - WIRE_CH_W / 2.0, wire_y0, -1.0),
    )
    cutters.append(wire_l)
    cutters.append(wire_r)

    # 6. Mid-span crossover clip recess (Z: 22.5 to 52.5 mm): narrows X to 20.0 mm
    # so the Phase Crossover Spacer (20.0 mm spine recess) clips cleanly over the strut
    waist_cut_w = (BODY_X - WAIST_X) / 2.0 + 1.0
    cutters.append(Part.makeBox(waist_cut_w, BODY_Y + 2.0, WAIST_ZH, App.Vector(-BODY_X / 2.0 - 1.0, -BODY_Y / 2.0 - 1.0, WAIST_Z0)))
    cutters.append(Part.makeBox(waist_cut_w, BODY_Y + 2.0, WAIST_ZH, App.Vector(WAIST_X / 2.0, -BODY_Y / 2.0 - 1.0, WAIST_Z0)))

    # 7. Flanged I-beam side pockets with transverse stiffening ribs
    pocket_depth = (BODY_X - WEB_THICK) / 2.0
    for z0, zlen in BAYS:
        p_left = Part.makeBox(
            pocket_depth,
            POCKET_Y_H,
            zlen,
            App.Vector(-BODY_X / 2.0, POCKET_Y_0, z0),
        )
        cutters.append(p_left)
        p_right = Part.makeBox(
            pocket_depth,
            POCKET_Y_H,
            zlen,
            App.Vector(BODY_X / 2.0 - pocket_depth, POCKET_Y_0, z0),
        )
        cutters.append(p_right)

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
        if arg.endswith("bt4v_spine_segment.py"):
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
    shape = build_spine_segment()
    verify_shape(
        shape,
        "BT4V_Spine_Segment",
        EXPECT_EXTENTS,
        EXPECT_VOLUME,
        out_path,
    )
    print("BT4-V Spine Segment generator completed successfully.", flush=True)


# --------------------------------------------------------------------------
# EXECUTION CONTRACT
# --------------------------------------------------------------------------
try:
    main()
except Exception as exc:
    print("ERROR: BT4-V Spine Segment generation failed: %r" % (exc,), file=sys.stderr, flush=True)
    traceback.print_exc()
    sys.exit(1)

sys.exit(0)
