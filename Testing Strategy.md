# BT4-V Testing Strategy

**Version:** 0.4.0  
**Applies to:** BT4-V 3D Printed Antenna, revision v0.4.0  
**Requirements baseline:** `Requirements.md` v0.4.0  

---

## 1. Overview & Verification Philosophy

BT4-V is a physical 3D modelling, CAD script generation, and fabrication project, not a software application.
There is **no unit-test framework and no automated software unit-test suite**, and none is required.

Verification is divided into two distinct tiers:
1. **Automated CAD & Build Regression Testing:** Validated via the headless build orchestrator `bt4v_generate_all.sh` and the 9 Python generators in `python/`. This verifies solid/shell validity, bounding box extents, `v0.4.0` volume baselines, CLI exit codes (`0` / `1` / `2`), configurable output overrides, and PNG rendering.
2. **Physical Human-Gated Acceptance Testing:** Carried out by the builder during printing, `3.0 mm` THHN window-stripping, `M3`/`M4` assembly, `700 × 500 mm` top-pane window mounting, and live television reception verification. These tests cannot be completed by an automated agent without explicit builder confirmation.

---

## 2. Automated CAD Regression Testing

### 2.1 The Sandbox Build Regression

Prior to any git commit or release of CAD scripts, the entire pipeline must pass the headless build regression. Because the FreeCAD snap environment cannot access `/tmp`, execution must occur either in the workspace or in a disposable sandbox directory such as `$HOME/bt4v-verify`:

```bash
# Example verification execution:
FREECAD_CMD=/snap/bin/freecad.cmd ./bt4v_generate_all.sh
# or on native Linux FreeCAD builds:
FREECAD_CMD=freecadcmd ./bt4v_generate_all.sh
```

### 2.2 Verification Checks

Every full regression run must verify the following automated criteria:

1. **Artifact Count & Existence:**
   - All 7 STL meshes exist and are non-empty in `stl/`:
     - `BT4V_Center_Feed.stl`
     - `BT4V_Bay_Bracket.stl`
     - `BT4V_Spine_Segment.stl`
     - `BT4V_Phase_Crossover.stl`
     - `BT4V_Bowtie_Backing.stl`
     - `BT4V_Hanging_Cap.stl`
     - `BT4V_Fit_Coupon.stl`
   - Both PNG deliverables exist at the repository root:
     - `BT4-V 2D Drawing.png`
     - `BT4-V Parts Preview.png`
2. **Solid Validity & `v0.4.0` Geometry Baselines:**
   - Every STL must represent exactly **1 solid and 1 shell** (`len(shape.Solids) == 1`, `len(shape.Shells) == 1`), with `shape.isValid() == True`.
   - Measured bounding boxes must match `Requirements.md` §16.3 nominal dimensions within **±0.1 mm** (`40×18×85`, `50×18×40`, `30×14×85`, `35×12×30`, `164×12×8`, `44×18×30`, and `90×50×10 mm`).
   - Measured volumes must agree with the `v0.4.0` baseline table in `Requirements.md` §16.3 within **±2%** (`24,000`, `19,000`, `15,500`, `6,100`, `2,000`, `7,400`, and `26,500 mm³`; `198,600 mm³` / `~205 g` 34-part production set).
3. **Exit Code & Override Propagation:**
   - All 9 generators return `0` on successful export or `-h` / `--help`.
   - Runtime, boolean CSG, manifold/tolerance, or export failures terminate with exit code `1`.
   - Unrecognized option flags (`-*`), excess positional arguments (`>1`), or empty/whitespace `OUT_PATH` / `[output_path]` overrides terminate with exit code `2`.
4. **Drawing & Preview Integrity:**
   - `bt4v_drawing.py` and `bt4v_preview.py` must run without error and generate non-empty (`>10 kB`) PNG files matching their target pixel resolutions (`2200 × 1500` and `1800 × 800`) and `(v0.4.0)` metadata.

---

## 3. Physical Human-Gated Test Procedures

Physical acceptance items must be evaluated and confirmed by the builder:

### 3.1 Step 1 — Fit Coupon Verification
Print `stl/BT4V_Fit_Coupon.stl` first on the target printer and filament profile:
- **THHN wire fit:** Test `3.0 mm` OD insulated 12 AWG solid copper THHN wire in the `[2.9, 3.0, 3.1, 3.2] × 3.0 mm` friction channels and `[2.35, 2.45, 2.55] mm` C-clip snap channels over a `Ø3.15 mm` circular cavity. Confirm positive snap retention without rattle.
- **Terminal hardware & saddle fit:** Verify `M4 × 20 mm` Phillips round/pan-head screws pass smoothly through `Ø4.3 mm` clearance holes, `M4` hex nuts seat firmly in `7.2 mm AF × 3.5 mm` pockets, and stripped `2.05 mm` bare copper clamps proud (`+0.55 mm`) on the stepped `1.5 mm` tangent saddle under an `~9.0 mm` OD `M4` flat washer.
- **Center-feed lug & phase pitch fit:** Check the `19.0 mm` `M4` terminal posts (`X = ±9.5 mm`) alongside `25.0 mm` phase-line grooves (`X = ±12.5 mm`) against **RCA VH101R** fork/spade lugs.
- **Spine & strut joint tolerances:** Check the `12.0 × 8.0 × 10.0 mm` spine tenon/mortise fit with `Ø3.3 mm` `M3` cross-bolt holes + `5.7 mm AF × 2.8 mm` captured `M3` hex nut pocket, and the `4.2 × 6.2 × 4.2 mm` backing-strut root socket.
- **Decision:** If tolerances are too tight or loose, adjust slicer XY compensation / flow rate or generator parameters in `python/` and regenerate before printing the 34 production parts.

### 3.2 Step 2 — THHN Window-Stripping, Whisker Bending & Backing Strut Rigidity
- Cut `3.0 mm` OD 12 AWG solid copper THHN wire (`4 × 676 mm` VHF bent to `25.5°` flare / `333 mm` arms / `147 mm` tine spread; `4 × 360 mm` UHF bent to `32.5°` flare / `175 mm` arms / `98 mm` tine spread; `2 × 370 mm` phase lines), stripping localized `10–12 mm` `2.05 mm` bare-copper contact windows while keeping THHN insulation intact everywhere else.
- Snap **1 × `BT4V_Bowtie_Backing.stl`** (`164.0 mm`) onto each of the 8 insulated UHF whisker arms (`8` pcs) and **2 × daisy-chained `BT4V_Bowtie_Backing.stl`** onto each of the 8 insulated VHF whisker arms (`16` pcs, `24` total), locking their `4.0 × 6.0 × 4.0 mm` root tenons into the Bay Bracket lateral wing sockets.
- **Droop test:** Mount each whisker assembly in its Bay Bracket and hold horizontally (`674.2 mm` VHF span, `361.0 mm` UHF span). Confirm that the continuous backing struts lock the flare angle and eliminate wire sagging under gravity from root to tip.

### 3.3 Step 3 — Modular `M3` Spine, Offset `M4` Clamping & Free-Hanging Balun Assembly
- Print the 34-part production set (`~205 g`) and assemble the 8-piece modular spine (Top Hanging Cap → Bay Bracket 1 → Spine Segment 1 → Bay Bracket 2 → Center Feed Hub → Bay Bracket 3 → Spine Segment 2 → Bay Bracket 4), locking all **7 joints** with `2 × M3 × 14/16 mm` screws (Spine Segments) + `5 × M3 × 20 mm` screws (Brackets/Hub/Cap) into the rear captured `M3` hex nuts.
- Verify that all adjacent bay centers sit at the exact **105.0 mm** pitch (`315.0 mm` active 4-bay span, `390.0 mm` spine-only height).
- Dry-fit, mark, window-strip (`5 × 10–12 mm` bare-copper windows per wire), and route the two `370 mm` THHN phase lines through both Phase Crossover Spacers, verifying `≥5.0 mm` solid dielectric separation plus intact THHN insulation across both `180°` crossovers.
- Clamp all 8 stripped whisker apexes and the **free-hanging RCA VH101R** (`20.5 mm` max cone OD) fork lugs onto the `1.5 mm` saddles using `10 × M4 × 20 mm` Phillips pan-head screws + `M4` flat washers + rear captured `M4` hex nuts at `X = ±9.5 mm`, and secure the 75 Ω RG6 coax cable with nylon zip-ties through the `5.0 × 2.2 mm` lower-spine strain-relief slots.

### 3.4 Step 4 — `700 × 500 mm` Top-Pane Window Suspension & Signal Verification
- Suspend the assembled **`674.2 × 470.0 mm`** antenna inside a **`700 × 500 mm` (`70 × 50 cm`) upper window pane** using the dual `Ø5.0 mm` Top Hanging Cap eyelets (`≥1 kg` hooks/cord).
- Confirm full physical clearance inside the `700 mm` window width (`12.9 mm` margin per side), above the `500 mm` mid-window sash lock (`30.0 mm` vertical margin), and completely clear of lower-pane metallic insect screens.
- Connect the 75 Ω RG6 coaxial downlead to the television tuner and run a channel scan / signal meter check across target broadcast bands:
  - VHF-High: Local broadcast channels (Channels 7–13, `174–216 MHz`).
  - UHF: Local broadcast channels (Channels 14–36, `470–608 MHz`).

---

## 4. SDLC Workflow & Commit Gating

- **No Unit Test Suite:** Do not create a `tests/` directory or pytest suites.
- **`sdlc-commit` / `sdlc-implement` Integration:**
  - Automated test gate is the execution of `./bt4v_generate_all.sh` and verification of output geometry against `Requirements.md` §16.3.
  - Physical test steps (print fit, droop test, top-pane window fit, TV reception) remain unchecked in `Plan.md` until builder verification.
- **Safety Rule:** Never hand-edit STL files. STLs in `stl/` are reproducible build artifacts generated from `python/bt4v_*.py`.
