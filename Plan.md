# BT4-V 3D Printed Antenna — Implementation Plan

**Version 0.4.0**

---

## Revision Context: `v0.3.0` → `v0.4.0` Compact Top-Pane Window & Caliper-Verified Hardware Redesign

This implementation plan transitions the **BT4-V 3D Printed Antenna** directly from `Plan.md` **v0.3.0** to **v0.4.0**, aligning with `Requirements.md` **v0.4.0** (zero intermediate revisions skipped). While retaining the 4-bay horizontally polarised (`0°` tilt) VHF-High/UHF co-phased array topology (`RF Channels 7–36`, `174–216 MHz` & `470–608 MHz`) and 34-part modular print count, **v0.4.0** introduces six coordinated mechanical, electrical, and dimensional upgrades so the entire assembled antenna hangs inside a compact **`700 × 500 mm` (`70 × 50 cm`) upper window pane** using caliper-verified **`3.0 mm` OD 12 AWG THHN wire** and standard metric **`M4` / `M3` fasteners**:

| Redesign Pillar | `v0.4.0` Architectural Specification | Engineering Rationale |
|---|---|---|
| **1. Compact `700 × 500 mm` Top-Pane Envelope & `105.0 mm` Bay Pitch** | True assembled extents of **`674.2 × 470.0 mm`** (`67.4 × 47.0 cm`), unified **`105.0 mm`** center-to-center bay pitch (`315.0 mm` active 4-bay span, `390.0 mm` spine-only height), and Top Hanging Cap (`+45.0 mm` above Bay 1 center) tucked **`32.5 mm` below** Bay 1's upper VHF whisker tips. | Clears a `700 × 500 mm` upper window frame with `12.9 mm` lateral margin per side and `30.0 mm` vertical clearance above a `500 mm` mid-window sash lock and lower-pane metallic insect screen, while center hooks add zero extra height. |
| **2. Caliper-Verified `3.0 mm` OD THHN Insulation Retention & Stepped Saddles** | Retains **`3.0 mm` OD** PVC/nylon jacket (`2.05 mm` bare copper core) everywhere except **`10–12 mm` stripped bare-copper contact windows** at the 8 whisker apexes and 10 phase-line clamp stations; steps clamp grooves to **`1.5 mm` deep** (`+0.55 mm` proud bare copper under `Ø9.0 mm` `M4` washers). Recalibrates cuts to **`333 mm` VHF arms** (`676 mm` cut, `147 mm` spread, `674.2 mm` span @ `25.5°`), **`175 mm` UHF arms** (`360 mm` cut, `98 mm` spread, `361.0 mm` span @ `32.5°`), and **`2 × 370 mm` phase lines** (`~4.9 m` total). | Accounts for the `~3.8%` THHN dielectric velocity factor on UHF while providing positive C-clip grip, oxidation protection, secondary crossover insulation, and direct metal-to-metal clamping on bare copper windows. |
| **3. Tangent-Offset `M4 × 20 mm` Clamping Terminals (`X = ±9.5 mm`)** | Offsets all 10 `M4` clamping through-holes (`Ø4.3 mm`) to **`X = ±9.5 mm` (`19.0 mm` pitch)** tangent alongside the continuous straight **`X = ±12.5 mm` (`25.0 mm` pitch)** phase grooves across a uniform **`18.0 mm` body depth** (`10 × M4 × 20 mm` Phillips round/pan-head screws + `M4` flat washers + rear `7.2 mm AF × 3.5 mm` captured hex nuts). | Prevents straight `X = ±12.5 mm` copper phase lines from obstructing the `M4` bolt holes while keeping both the stripped phase wire (`X = ±11.5..13.5 mm`) and stripped apex/lug under the `Ø9.0 mm` `M4` washer (`X = ±5.0..14.0 mm`) with one screw length. |
| **4. Slim `18.0 mm` Center Feed Hub, Free-Hanging Balun & Spine Strain Relief** | Slims Center Feed Hub to **`40.0 × 18.0 × 85.0 mm`** (`24,000 mm³`), removes the recessed balun housing pocket, mounts the commercial **RCA VH101R** (`20.5 mm` max cone OD, `300:75 Ω` 4:1) via its fork lugs on the `+Y` front face to hang freely, and adds **`5.0 × 2.2 mm` zip-tie RG6 strain-relief slots** on both the Center Feed Hub (`Z ≈ 14–18 mm`) and all 4 Bay Brackets (`X = 0, Z ≈ 23.0 mm`). | Accommodates the `20.5 mm` tapered VH101R cone without bulky hub depth (`~120+ mm` above the `500 mm` sash lock) while transferring 100% of RG6 coaxial cable weight onto the rigid lower spine. |
| **5. `M3` Captured-Nut Modular Spine Interlock Joints (7 Active Joints)** | Upgrades all 7 modular `12.0 × 8.0 × 10.0 mm` tenon/mortise spine joints to **`Ø3.3 mm` `M3` through-bolts** with rear `-Y` **`5.7 mm AF` captured `M3` hex nut pockets**: **`2.2 mm` deep** on the 2 × `14.0 mm` Spine Segments (`2 × M3 × 14/16 mm` screws) and **`2.8 mm` deep** on the 4 × Bay Brackets + Center Feed Hub + Top Hanging Cap (`5 × M3 × 20 mm` screws; `7 × M3` hex nuts total). | Replaces non-standard `M2.5` hardware / loose pins with positive threaded `M3` clamping while preserving solid wall backing behind every `8.0 mm` mortise socket. |
| **6. Compact `85 mm` Spine Segments, `164 mm` Backing Struts & `~205 g` Mass** | Shortens Spine Segments to **`30.0 × 14.0 × 85.0 mm`** (`15,500 mm³`) and Bowtie Backing Struts to **`164.0 × 12.0 × 8.0 mm`** (`160.0 mm` active + `4.0 mm` tenon, `2,000 mm³`) with a **`2.45 mm` snap throat / `Ø3.15 mm` circular cavity**, reducing the 34-part set to **`198,600 mm³` (`~205 g`)** and updating Fit Coupon test stations. | Enables flat zero-support printing on compact **`180 × 180 mm`** beds (as well as `220 × 220` and `235 × 235 mm` beds), locks `3.0 mm` THHN with zero rattle, and calibrates all `v0.4.0` tolerances on one bench coupon. |

---

## Section 1: Current State Assessment

### 1.1 Component & Deliverable Verification Table

| Deliverable / File Path | Current Measured State in Repository | `Requirements.md` `v0.4.0` Target | Assessment Status |
|---|---|---|---|
| **Center Feed Hub** (Qty 1)<br>`python/bt4v_center_feed.py`<br>`stl/BT4V_Center_Feed.stl` | `40.0 × 24.0 × 110.0 mm`, `42,053.92 mm³`; includes recessed balun pocket, `X = ±12.5 mm` (`Z = 50.0 mm`) `M4` holes without saddles, `Ø2.6 mm` pin holes, and `4.0 × 2.0 mm` zip-tie slot. | `40.0 × 18.0 × 85.0 mm` (`±0.1 mm`), `24,000 mm³` (`±2%`: `23,520–24,480 mm³`); no balun pocket, `X = ±9.5 mm` (`Z = 37.5 mm`) `M4` clamps + `1.5 mm` saddles (`Z = 32.5..42.5 mm`), `Ø3.3 mm` `M3` + `5.7 × 2.8 mm` rear nut pocket at `Z = 5.0 mm`, `5.0 × 2.2 mm` zip-tie slot at `Z ≈ 14–18 mm`. | **Pending `v0.4.0` Update** |
| **Whisker Bay Bracket** (Qty 4)<br>`python/bt4v_bay_bracket.py`<br>`stl/BT4V_Bay_Bracket.stl` | `50.0 × 18.0 × 40.0 mm`, `19,181.20 mm³`; `X = ±12.5 mm` `M4` holes without saddles, `Ø2.6 mm` pin holes, no central spine zip-tie slot; 4 × `4.2 × 6.2 × 4.2 mm` wing sockets already present. | `50.0 × 18.0 × 40.0 mm` (`±0.1 mm`), `19,000 mm³` (`±2%`: `18,620–19,380 mm³`); `X = ±9.5 mm` (`Z = 15.0 mm`) `M4` clamps + tangent apex wrap + `1.5 mm` saddles (`Z = 10.0..20.0 mm`), `Ø3.3 mm` `M3` + `5.7 × 2.8 mm` rear nut pocket at `Z = 5.0 mm`, `5.0 × 2.2 mm` zip-tie slot at `X = 0, Z ≈ 23.0 mm`. | **Pending `v0.4.0` Update** |
| **Spine Segment** (Qty 2)<br>`python/bt4v_spine_segment.py`<br>`stl/BT4V_Spine_Segment.stl` | `30.0 × 14.0 × 110.0 mm` (`100.0 mm` active + `10.0 mm` tenon), `21,181.95 mm³`; waist at `Z = 35.0..65.0 mm`, `Ø2.6 mm` pin holes, no rear nut pocket. | `30.0 × 14.0 × 85.0 mm` (`75.0 mm` active + `10.0 mm` tenon, `±0.1 mm`), `15,500 mm³` (`±2%`: `15,190–15,810 mm³`); `20.0 × 30.0 mm` waist at `Z = 22.5..52.5 mm`, rescaled I-beam pockets, `Ø3.3 mm` `M3` at `Z = 80.0` & `5.0 mm` + `5.7 × 2.2 mm` rear nut pocket at `Z = 5.0 mm`. | **Pending `v0.4.0` Update** |
| **Phase Crossover Spacer** (Qty 2)<br>`python/bt4v_phase_crossover.py`<br>`stl/BT4V_Phase_Crossover.stl` | **Geometry Verified / Compliant:** `1 Solid`, `1 Shell`, `Valid: True`, `35.0 × 12.0 × 30.0 mm`, `6,100.00 mm³` (`0.0%` vs `6,100 mm³`), `25.0 mm` pitch `3.2 × 3.0 mm` crossing channels, `6.0 mm` (`≥5.0 mm`) dielectric bridge, `20.0 mm` spine snap clip. Docstring cites `v0.3.0`; `parse_args()` lacks `>1` positional / empty `OUT_PATH` `exit 2` guard. | `35.0 × 12.0 × 30.0 mm` (`±0.1 mm`), `6,100 mm³` (`±2%`: `5,978–6,222 mm³`), `v0.4.0` docstring & strict `exit 2` CLI argument validation. | **Geometry Compliant** *(Minor CLI & Docstring Sync Pending)* |
| **Full-Length Bowtie Backing Strut** (Qty 24)<br>`python/bt4v_bowtie_backing.py`<br>`stl/BT4V_Bowtie_Backing.stl` | `180.0 × 12.0 × 8.0 mm` (`176.0 mm` active + `4.0 mm` tenon), `2,164.37 mm³`; `2.4 mm` snap throat over `Ø3.2 mm` cavity. | `164.0 × 12.0 × 8.0 mm` (`160.0 mm` active + `4.0 mm` tenon, `±0.1 mm`), `2,000 mm³` (`±2%`: `1,960–2,040 mm³`); `2.45 mm` snap throat over `Ø3.15 mm` circular cavity, rescaled I-beam pockets & windows. | **Pending `v0.4.0` Update** |
| **Top Hanging Cap** (Qty 1)<br>`python/bt4v_hanging_cap.py`<br>`stl/BT4V_Hanging_Cap.stl` | `44.0 × 18.0 × 30.0 mm`, `7,400.00 mm³`, dual `Ø5.0 mm` eyelets at `X = ±15.0, Z = 23.0 mm`; `Ø2.6 mm` pin hole at `Z = 5.0 mm` without rear `M3` nut pocket. | `44.0 × 18.0 × 30.0 mm` (`±0.1 mm`), `7,400 mm³` (`±2%`: `7,252–7,548 mm³`); `Ø3.3 mm` `M3` through-hole + `5.7 × 2.8 mm` rear nut pocket at `Z = 5.0 mm` (preserving `7,400 mm³` target). | **Pending `v0.4.0` Update** |
| **Fit Calibration Coupon** (Qty 1 Opt.)<br>`python/bt4v_fit_coupon.py`<br>`stl/BT4V_Fit_Coupon.stl` | `90.0 × 50.0 × 10.0 mm`, `26,497.36 mm³`; friction `[2.8..3.4]`, C-clip `[2.2, 2.4]` over `Ø3.3`, `M4` without `1.5 mm` saddle, `Ø2.6 mm` pin joint, `25.0 mm` studs; Station 6 `4.2 × 6.2 × 4.2 mm` socket already present. | `90.0 × 50.0 × 10.0 mm` (`±0.1 mm`), `26,500 mm³` (`±2%`: `25,970–27,030 mm³`); friction `[2.9, 3.0, 3.1, 3.2]`, C-clip `[2.35, 2.45, 2.55]` over `Ø3.15`, `M4` + `1.5 mm` saddle, `M3` `Ø3.3 mm` + `5.7 × 2.8 mm` nut joint, `19.0 mm` `M4` lug posts + `25.0 mm` phase grooves, Station 6 `4.2 × 6.2 × 4.2 mm` socket retained. | **Pending `v0.4.0` Update** |
| **2D Technical Drawing**<br>`python/bt4v_drawing.py`<br>`BT4-V 2D Drawing.png` | `2200 × 1500 px`, `357,205 B` (`>10 kB`); renders `v0.3.0` geometry, tables, and notes; `parse_args()` validates flags/`>1` args (`exit 2`) but lacks empty `OUT_PATH` check. | `2200 × 1500 px` (`>10 kB`); `(v0.4.0)` title block, View A (`105.0 mm` pitch, `674.2 × 470.0 mm` in `700 × 500 mm` top window pane, `333/175 mm` arms, `164 mm` struts, `X = ±9.5 mm` offset `M4` clamps), View B (`18.0 mm` hub, free-hanging `20.5 mm` cone VH101R, zip-tie strain relief, `7` `M3` joints), `v0.4.0` BOM/wire/hardware tables + empty `OUT_PATH` check. | **Pending `v0.4.0` Update** |
| **3D Parts Preview**<br>`python/bt4v_preview.py`<br>`BT4-V Parts Preview.png` | `1800 × 800 px`, `151,138 B` (`>10 kB`); CLI `parse_args()` fully compliant (`exit 0` / `exit 2`); renders `v0.3.0` part cards and assembly stack. | `1800 × 800 px` (`>10 kB`); updated 7 `v0.4.0` part cards + Card 08 8-piece / 7-joint `M3` assembly stack (`674.2 × 470.0 mm`, `~205 g`, `180×180+ mm` beds). | **Pending `v0.4.0` Update** |
| **Build Orchestrator**<br>`bt4v_generate_all.sh` | **Verified / Compliant:** POSIX bash (`set -euo pipefail`), `FREECAD_CMD` & `PYTHON_CMD` overrides, `mkdir -p stl`, runs all 9 generators in `Requirements.md` §13.1 sequence, verifies 7 non-empty STLs + 2 PNGs (`> 10,240 B`), exits `0`. | Same orchestration contract (`Requirements.md` §13.1), used to regenerate all 7 git-ignored `stl/BT4V_*.stl` meshes and both root PNGs for `v0.4.0`. | **Verified / Compliant** |
| **Companion Documentation**<br>`ASSEMBLY.md`, `BT4-V BOM.md`, `README.md`, `Testing Strategy.md`, `Bugs.md` | `Requirements.md` is updated to `v0.4.0`; `ASSEMBLY.md`, `BT4-V BOM.md`, `README.md`, and `Testing Strategy.md` remain at `v0.3.0`; `Bugs.md` header cites `v0.1.0` (`0` open bugs). | Full synchronization across `ASSEMBLY.md`, `BT4-V BOM.md`, `README.md`, `Testing Strategy.md`, and `Bugs.md` to `Requirements.md` `v0.4.0`. | **Pending `v0.4.0` Sync** |

### 1.2 Remaining Structural, Functional & Documentation Drift Breakdown

1. **`python/bt4v_center_feed.py` (`stl/BT4V_Center_Feed.stl`):**
   - Resize active body from `40.0 × 24.0 × 100.0 mm` (`110.0 mm` total Z) to **`40.0 × 18.0 × 75.0 mm`** (`85.0 mm` total Z including `+Z` `12.0 × 8.0 × 10.0 mm` tenon) and update `EXPECT_EXTENTS = (40.0, 18.0, 85.0)` and `EXPECT_VOLUME = 24000.0`.
   - Remove the recessed RCA VH101R balun cradle, F-connector neck, and lead breakout cutouts (`BALUN_CRADLE_*`, `BALUN_NECK_*`, `BALUN_LEAD_*`) so the balun hangs freely on `+Y`.
   - Keep continuous straight `3.2 × 3.0 mm` front phase channels at `X = ±12.5 mm` (`25.0 mm` pitch), step channel floor to a **`1.5 mm` deep clamping saddle across `Z = 32.5..42.5 mm`**, and relocate the 2 × `M4` (`Ø4.3 mm`) through-holes + rear `7.2 mm AF × 3.5 mm` captured hex nut pockets to **`X = ±9.5 mm` (`19.0 mm` pitch), `Z = 37.5 mm`**.
   - Upgrade spine interlock holes to **`Ø3.3 mm` `M3`** at `Z = 80.0 mm` (top tenon) and `Z = 5.0 mm` (bottom mortise), adding a rear **`5.7 mm AF × 2.8 mm` deep** captured `M3` hex nut pocket on `-Y` at `Z = 5.0 mm`.
   - Enlarge lower-spine RG6 zip-tie pass-through slot to **`5.0 × 2.2 mm`** at `Z ≈ 14–18 mm` (above the `Z = 0..10 mm` mortise) and tune I-beam shoulders/lightening pockets to `24,000 mm³` (`±2%`) while maintaining full `18.0 mm` Y depth at the bottom mortise and central `M4` bosses.
2. **`python/bt4v_bay_bracket.py` (`stl/BT4V_Bay_Bracket.stl`):**
   - Retain `50.0 × 18.0 × 40.0 mm` extents (`30.0 mm` active + `10.0 mm` tenon) and 4 × `4.2 × 6.2 × 4.2 mm` lateral wing sockets, updating `EXPECT_VOLUME = 19000.0`.
   - Relocate the 2 × `M4` (`Ø4.3 mm`) clamping holes + rear `7.2 mm AF × 3.5 mm` hex nut pockets to **`X = ±9.5 mm` (`19.0 mm` pitch), `Z = 15.0 mm`**, shape rounded stripped-wire apex wrap seats tangent to the `X = ±12.5 mm` (`25.0 mm` pitch) vertical phase channels, and step the clamping saddle floor up to **`1.5 mm` deep across `Z = 10.0..20.0 mm`**.
   - Upgrade top tenon (`Z = 35.0 mm`) and bottom mortise (`Z = 5.0 mm`) cross-holes to **`Ø3.3 mm` `M3`**, adding a rear **`5.7 mm AF × 2.8 mm` deep** captured `M3` hex nut pocket at `Z = 5.0 mm`.
   - Add an integrated **`5.0 × 2.2 mm`** zip-tie pass-through slot in the central spine web (`X = 0, Z ≈ 23.0 mm`, clear of mortise and `M4` bosses) for lower-bay RG6 coax strain relief, calibrating rear pocket depth to `19,000 mm³` (`±2%`).
3. **`python/bt4v_spine_segment.py` (`stl/BT4V_Spine_Segment.stl`):**
   - Shorten active body from `100.0 mm` to **`75.0 mm`** (`85.0 mm` total Z with `+Z` `10.0 mm` tenon), updating `EXPECT_EXTENTS = (30.0, 14.0, 85.0)` and `EXPECT_VOLUME = 15500.0`.
   - Shift the `20.0 mm` wide × `30.0 mm` tall Phase Crossover Spacer clip waist to **`Z = 22.5..52.5 mm`** and rescale the flanged I-beam lightening bays to fit `Z = 11.0..74.0 mm` at `15,500 mm³` (`±2%`).
   - Upgrade spine interlock holes to **`Ø3.3 mm` `M3`** at `Z = 80.0 mm` and `Z = 5.0 mm`, adding a rear **`5.7 mm AF × 2.2 mm` deep** captured `M3` hex nut pocket at `Z = 5.0 mm` (preserving solid wall backing behind the `8.0 mm` mortise inside the `14.0 mm` body).
4. **`python/bt4v_phase_crossover.py` (`stl/BT4V_Phase_Crossover.stl`) & Shared FreeCAD Contract Polish:**
   - Preserve verified `35.0 × 12.0 × 30.0 mm` / `6,100.00 mm³` solid geometry while refreshing module docstrings to `v0.4.0` (`3.0 mm` OD THHN wire).
   - Across all **7 FreeCAD generators**, enforce `shells == 1` alongside `solids == 1` inside `verify_shape()` (`Requirements.md` §16.3) and tighten `parse_args()` so `>1` positional arguments or an empty/whitespace `OUT_PATH` exits with code **`2`** (matching `bt4v_preview.py`).
5. **`python/bt4v_bowtie_backing.py` (`stl/BT4V_Bowtie_Backing.stl`):**
   - Shorten overall length from `180.0 mm` to **`164.0 mm`** (`160.0 mm` active body span + `4.0 mm` `-X` root tenon, `+X` `4.2 × 6.2 × 4.2 mm` tip mortise), updating `EXPECT_EXTENTS = (164.0, 12.0, 8.0)` and `EXPECT_VOLUME = 2000.0`.
   - Retune top C-clip channel to a **`2.45 mm` snap throat** opening into a **`Ø3.15 mm` circular wire cavity** for `3.0 mm` OD 12 AWG THHN insulation, and rescale I-beam truss pockets/lightening windows to hit `2,000 mm³` (`±2%`).
6. **`python/bt4v_hanging_cap.py` (`stl/BT4V_Hanging_Cap.stl`):**
   - Retain `44.0 × 18.0 × 30.0 mm` extents, `7,400 mm³` volume baseline, and dual `Ø5.0 mm` eyelets (`X = ±15.0, Z = 23.0 mm`), upgrading the `Z = 5.0 mm` cross-hole to **`Ø3.3 mm` `M3`** with a rear **`5.7 mm AF × 2.8 mm` deep** captured `M3` hex nut pocket and recalibrating `ARM_Y` to keep volume centered on `7,400 mm³` (`±2%`).
7. **`python/bt4v_fit_coupon.py` (`stl/BT4V_Fit_Coupon.stl`):**
   - Retain `90.0 × 50.0 × 10.0 mm` extents, `26,500 mm³` target volume, and Station 6 (`4.2 × 6.2 × 4.2 mm` backing-strut root mortise socket on the full-height top deck).
   - Update Station 1 to **`[2.9, 3.0, 3.1, 3.2] mm` × `3.0 mm`** THHN friction channels; Station 2 to **`[2.35, 2.45, 2.55] mm`** C-clip mouths over a **`Ø3.15 mm`** round cavity; Station 3 to `M4` (`Ø4.3 mm` hole + `7.2 × 3.5 mm` hex nut pocket) alongside a stepped **`1.5 mm` bare-copper clamping saddle**; Station 4 (`12 × 8 × 10 mm` tenon & mortise) to **`Ø3.3 mm` `M3`** cross-bolt holes + **`5.7 × 2.8 mm`** captured `M3` hex nut pocket; and Station 5 to **`19.0 mm` pitch `M4` terminal posts alongside `25.0 mm` pitch phase-line grooves**, recalibrating `CAL_POCKET_LEN` to `26,500 mm³` (`±2%`).
8. **`python/bt4v_drawing.py` (`BT4-V 2D Drawing.png`):**
   - Update title block to `"BT4-V 3D PRINTED ANTENNA — 4-BAY BOWTIE + VHF (v0.4.0)"` (`2200 × 1500 px`, `>10 kB`), add empty `OUT_PATH` `exit 2` check in `parse_args()`, and redraw View A (`105.0 mm` bay pitch, `315.0 mm` active bay span, `674.2 × 470.0 mm` true array extents inside a `700 × 500 mm` top window pane, `333 mm` VHF / `175 mm` UHF arms, `147 / 98 mm` spreads, `24 × 164.0 mm` backing struts, `X = ±9.5 mm` offset `M4` clamps along `25.0 mm` phase lines) and View B (`18.0 mm` slim Center Feed Hub, free-hanging `20.5 mm` cone RCA VH101R on `+Y`, lower-spine zip-tie RG6 strain relief, `7` `M3` captured-nut spine joints), plus `v0.4.0` RF, wire-cutting/window-stripping (`676 / 360 / 370 mm`), `M4`/`M3` hardware, and 34-part (`198,600 mm³`, `~205 g`) BOM tables.
9. **`python/bt4v_preview.py` (`BT4-V Parts Preview.png`) & `stl/BT4V_*.stl` Regeneration:**
   - Update all 7 STL preview cards and Card 08 (8-piece / 7-joint `M3` Modular Spine Assembly) to `v0.4.0` dimensions, volumes, callouts, `674.2 × 470.0 mm` envelope, `~205 g` mass, and `180×180+ mm` bed compatibility (`1800 × 800 px`, `>10 kB`), then execute `./bt4v_generate_all.sh` to regenerate all 7 git-ignored `stl/BT4V_*.stl` meshes and both PNGs.
10. **Project Markdown Documentation (`ASSEMBLY.md`, `BT4-V BOM.md`, `README.md`, `Testing Strategy.md`, `Bugs.md`):**
    - Synchronize all five documents to `v0.4.0`: `700 × 500 mm` top-pane installation (`674.2 × 470.0 mm`), `105.0 mm` bay pitch, `3.0 mm` THHN insulation retention with `10–12 mm` stripped bare-copper contact windows (`676 / 360 / 370 mm` cuts, `~4.9 m`), `164.0 mm` struts (`2.45 / Ø3.15 mm`), `X = ±9.5 mm` `10 × M4 × 20 mm` clamps on `1.5 mm` saddles, `M3` spine joints (`2 × M3 × 14/16 mm` + `5 × M3 × 20 mm` + `7 × M3` nuts), free-hanging `20.5 mm` cone RCA VH101R + `5.0 × 2.2 mm` zip-tie strain relief, `198,600 mm³` (`~205 g`) BOM, `180 × 180 mm`+ bed fit, and `Bugs.md` `v0.4.0` header baseline.

---

## Section 2: Core Engineering Decisions & Filename Consistency

### 2.1 Filename & Repository Path Consistency

All scripts execute from the repository root and conform strictly to `Requirements.md` §2:

```text
python/bt4v_center_feed.py      ──>  stl/BT4V_Center_Feed.stl       (Qty 1  — git-ignored)
python/bt4v_bay_bracket.py      ──>  stl/BT4V_Bay_Bracket.stl       (Qty 4  — git-ignored)
python/bt4v_spine_segment.py    ──>  stl/BT4V_Spine_Segment.stl     (Qty 2  — git-ignored)
python/bt4v_phase_crossover.py  ──>  stl/BT4V_Phase_Crossover.stl   (Qty 2  — git-ignored)
python/bt4v_bowtie_backing.py   ──>  stl/BT4V_Bowtie_Backing.stl    (Qty 24 — git-ignored)
python/bt4v_hanging_cap.py      ──>  stl/BT4V_Hanging_Cap.stl       (Qty 1  — git-ignored)
python/bt4v_fit_coupon.py       ──>  stl/BT4V_Fit_Coupon.stl        (Qty 1  — Optional, git-ignored)
python/bt4v_drawing.py          ──>  BT4-V 2D Drawing.png           (2200 × 1500 px — repo root)
python/bt4v_preview.py          ──>  BT4-V Parts Preview.png        (1800 × 800 px  — repo root)
bt4v_generate_all.sh            ──>  Headless master build & verification orchestrator
```

Companion engineering documentation at the repository root: `Requirements.md`, `Plan.md`, `Testing Strategy.md`, `ASSEMBLY.md`, `BT4-V BOM.md`, `README.md`, and `Bugs.md`.

### 2.2 Canonical `v0.4.0` Extents, Volumes & Tolerances (`Requirements.md` §16.3)

Every generated STL must satisfy `Solids == 1`, `Shells == 1`, `isValid() == True`, per-axis bounding box tolerance **`±0.1 mm`**, and solid volume tolerance **`±2%`**:

| Part File | Prod Qty | Nominal BBox (X × Y × Z mm) | Nominal Unit Volume (mm³) | Allowed ±2% Volume Envelope (mm³) | Total Set Volume (mm³) |
|---|---|---|---|---|---|
| `stl/BT4V_Center_Feed.stl` | `1` | `40.0 × 18.0 × 85.0` | `24,000` | `23,520 – 24,480` | `24,000` |
| `stl/BT4V_Bay_Bracket.stl` | `4` | `50.0 × 18.0 × 40.0` | `19,000` | `18,620 – 19,380` | `76,000` |
| `stl/BT4V_Spine_Segment.stl` | `2` | `30.0 × 14.0 × 85.0` | `15,500` | `15,190 – 15,810` | `31,000` |
| `stl/BT4V_Phase_Crossover.stl` | `2` | `35.0 × 12.0 × 30.0` | `6,100` | `5,978 – 6,222` | `12,200` |
| `stl/BT4V_Bowtie_Backing.stl` | `24` | `164.0 × 12.0 × 8.0` | `2,000` | `1,960 – 2,040` | `48,000` |
| `stl/BT4V_Hanging_Cap.stl` | `1` | `44.0 × 18.0 × 30.0` | `7,400` | `7,252 – 7,548` | `7,400` |
| **Production Set Total** | **`34`** | **`674.2 × 470.0` Assembled** | — | — | **`198,600` (`~205 g`)** |
| `stl/BT4V_Fit_Coupon.stl` *(Opt.)* | `1` | `90.0 × 50.0 × 10.0` | `26,500` | `25,970 – 27,030` | *(Bench calibration)* |

### 2.3 Core Mechanical & RF Engineering Alignment

- **Unified `105.0 mm` Modular Spine Stack & `700 × 500 mm` Window Fit:** Assembling the 8 spine components (Top Hanging Cap → Bay 1 → Spine Segment 1 → Bay 2 → Center Feed Hub → Bay 3 → Spine Segment 2 → Bay 4) spaces every adjacent bay pair by `15.0 mm` (Bay Bracket half-body) + `75.0 mm` (active Spine Segment or Center Feed Hub) + `15.0 mm` (Bay Bracket half-body) = **`105.0 mm`** (`Z = +157.5, +52.5, -52.5, -157.5 mm`; `315.0 mm` active 4-bay span; `390.0 mm` spine-only height). With `±77.5 mm` outer VHF backing-strut vertical projection, true overall height is **`470.0 mm`** (`30.0 mm` margin inside `500.0 mm`), and the Top Hanging Cap (`+45.0 mm` above Bay 1 center) stays tucked **`32.5 mm` below** Bay 1's upper VHF tips.
- **`3.0 mm` THHN Retention & `1.5 mm` Bare-Copper Clamping Saddles:** Open wire guide channels measure `3.2 × 3.0 mm` (`+0.2 mm` clearance for `3.0 mm` OD THHN). At all 10 clamping stations (`Z = 10.0..20.0 mm` on Bay Brackets; `Z = 32.5..42.5 mm` on Center Feed Hub), `10–12 mm` stripped bare-copper (`2.05 mm` OD) windows seat on stepped **`1.5 mm` deep** saddles so bare copper protrudes `+0.55 mm` proud of the front plastic face for high-pressure metal-to-metal contact.
- **Tangent-Offset `M4 × 20 mm` Terminal Geometry (`X = ±9.5 mm`):** Positioning the `Ø4.3 mm` `M4` bolt holes and rear `7.2 mm AF × 3.5 mm` captured nut pockets at **`X = ±9.5 mm` (`19.0 mm` pitch)** keeps the bolt shanks clear of the straight continuous `X = ±12.5 mm` (`25.0 mm` pitch) phase wires while each `Ø9.0 mm` `M4` flat washer (`X = ±5.0..14.0 mm`) spans completely across both the stripped phase wire (`X = ±11.5..13.5 mm`) and the tangent stripped whisker apex or RCA VH101R fork lug across a uniform `18.0 mm` body depth.
- **Free-Hanging RCA VH101R & Lower-Spine Coax Strain Relief:** The commercial RCA VH101R (`20.5 mm` max cone OD) clamps directly onto the Center Feed Hub `M4` posts (`Z = 37.5 mm`) and hangs freely on `+Y`, while **`5.0 × 2.2 mm` zip-tie slots** on the Center Feed Hub (`Z ≈ 14–18 mm`) and Bay Brackets (`X = 0, Z ≈ 23.0 mm`) anchor the 75 Ω RG6 coaxial feedline to the lower spine with a slack loop to the balun F-connector.
- **`M3` Captured-Nut Spine Joints (`2.2 mm` vs `2.8 mm` Pocket Depths):** All 7 `12.0 × 8.0 × 10.0 mm` spine joints lock with `Ø3.3 mm` `M3` through-bolts threading into `-Y` `5.7 mm AF` anti-rotation hex pockets: `2.2 mm` deep on the 2 × `14.0 mm` Spine Segments (`2 × M3 × 14/16 mm` screws, preserving solid backing behind the `8.0 mm` mortise) and `2.8 mm` deep on the 5 × `18.0 mm` Brackets/Hub/Cap (`5 × M3 × 20 mm` screws).
- **`164.0 mm` Calibrated THHN C-Clip Backing Struts:** Each `BT4V_Bowtie_Backing.stl` (`160.0 mm` active span + `4.0 mm` `-X` tenon, `+X` `4.2 × 6.2 × 4.2 mm` tip mortise) grips `3.0 mm` THHN via a `2.45 mm` throat over a `Ø3.15 mm` cavity. One strut backs each `175 mm` UHF arm (`361.0 mm` span) and two daisy-chained struts back each `333 mm` VHF arm (`2 × [25.0 + 320.0 × cos(12.75°)] = 674.2 mm` span, `12.9 mm` margin per side inside `700.0 mm`).

---

## Section 3: Testing & Verification Status

Per `./Testing Strategy.md` (§1 & §4), BT4-V is a parametric CAD and physical fabrication project: **standalone unit-test frameworks and `tests/` directories are strictly prohibited**. All `v0.4.0` verification extends the existing two-layer workflow (`./bt4v_generate_all.sh` automated CAD/CLI gate + 4-step builder physical acceptance workflow):

### 3.1 Layer 1 — Automated CAD, Rendering & CLI Workflow Verification (Extending `./bt4v_generate_all.sh` & Generator Self-Checks)

- [x] **Extend FreeCAD `verify_shape()` & Execute `./bt4v_generate_all.sh` Across All 7 STL Generators:** Update `python/bt4v_center_feed.py`, `python/bt4v_bay_bracket.py`, `python/bt4v_spine_segment.py`, `python/bt4v_phase_crossover.py`, `python/bt4v_bowtie_backing.py`, `python/bt4v_hanging_cap.py`, and `python/bt4v_fit_coupon.py` for `v0.4.0` and run `./bt4v_generate_all.sh` to verify `Solids == 1`, `Shells == 1`, `isValid() == True`, `±0.1 mm` bounding boxes, `±2%` `v0.4.0` volume baselines (`24,000`, `19,000`, `15,500`, `6,100`, `2,000`, `7,400`, and `26,500 mm³`), and non-empty STL exports in `stl/`.
- [x] **Extend Pillow Image Generation Workflow in `./bt4v_generate_all.sh`:** Update `python/bt4v_drawing.py` and `python/bt4v_preview.py` for `v0.4.0` and verify via `./bt4v_generate_all.sh` that `BT4-V 2D Drawing.png` (`2200 × 1500 px`, `>10 kB`) and `BT4-V Parts Preview.png` (`1800 × 800 px`, `>10 kB`) render all `v0.4.0` part geometries, `(v0.4.0)` title block, `~205 g` 34-part BOM, `M4`/`M3` hardware stack, THHN window-stripping callouts, free-hanging VH101R + zip-tie strain relief, and `700 × 500 mm` top-pane envelope notes cleanly with zero text overlaps.
- [x] **Custom Configurable Setting / Override → Output Verification:** Exercise non-default configurable environment and CLI overrides (`OUT_PATH`, positional `[output_path]` argument, `FREECAD_CMD`, and `PYTHON_CMD`) pointing to a Snap-accessible workspace or `$HOME` test directory (never `/tmp` and never relying solely on default output paths), verifying that custom-path STL and PNG outputs are created and non-empty, `-h` / `--help` exits `0`, and unrecognized flags, empty `OUT_PATH=""`, or excess positional arguments exit `2` across all 9 scripts before cleaning up all temporary custom verification artifacts.

### 3.2 Layer 2 — Physical Human-Gated Acceptance Workflow (Extending `Testing Strategy.md` §3.1–§3.4)

- [ ] **Step 1 (`§3.1` Fit Coupon Calibration):** Print `stl/BT4V_Fit_Coupon.stl` first on the target printer/filament and verify `3.0 mm` OD 12 AWG THHN fit in `2.9–3.2 mm` friction channels and `2.35–2.55 mm` (`Ø3.15 mm`) C-clip snap channels, `M4 × 20 mm` + `7.2 × 3.5 mm` hex nut + `1.5 mm` bare-copper saddle clamping, `19.0 mm` `M4` terminal posts + `25.0 mm` phase grooves with RCA VH101R fork lugs, `M3` (`Ø3.3 mm` + `5.7 × 2.8 mm` nut) spine joint fit, and `4.2 × 6.2 × 4.2 mm` backing-strut root socket fit.
- [ ] **Step 2 (`§3.2` THHN Window-Stripping, Whisker Bending & Backing Strut Rigidity):** Cut `3.0 mm` OD 12 AWG THHN (`4 × 676 mm` VHF bent to `25.5°` / `333 mm` arms, `4 × 360 mm` UHF bent to `32.5°` / `175 mm` arms, `2 × 370 mm` phase lines), strip `10–12 mm` `2.05 mm` bare-copper contact windows at apexes and clamping stations while keeping THHN intact elsewhere, snap `24 × BT4V_Bowtie_Backing.stl` (`164.0 mm`; 1/UHF arm, 2 daisy-chained/VHF arm), and confirm zero gravity sag in the horizontal cantilever droop test across the `674.2 mm` VHF span.
- [ ] **Step 3 (`§3.3` Modular `M3` Spine, Offset `M4` Clamping & Free-Hanging Balun Assembly):** Print the 34-part production set (`~205 g`), bolt all 7 `M3` captured-nut spine joints (`2 × M3 × 14/16 mm` on Spine Segments + `5 × M3 × 20 mm` on Brackets/Hub/Cap + `7 × M3` hex nuts) verifying exact `105.0 mm` bay pitch (`315.0 mm` active span), route `370 mm` THHN phase lines through both Phase Crossover Spacers (`≥5.0 mm` dielectric gap), clamp stripped whisker apexes + free-hanging RCA VH101R (`20.5 mm` cone) fork lugs under `10 × M4 × 20 mm` screws + `M4` washers at `X = ±9.5 mm` over the `1.5 mm` saddles, and anchor the RG6 coax with zip-ties through the `5.0 × 2.2 mm` lower-spine strain-relief slots.
- [ ] **Step 4 (`§3.4` `700 × 500 mm` Top-Pane Window Suspension & Live DTV Scan):** Hang the `674.2 × 470.0 mm` array inside a `700 × 500 mm` upper window pane from the dual `Ø5.0 mm` Top Hanging Cap eyelets, verify full physical clearance above the `500 mm` mid-window sash lock and lower-pane metallic insect screen, and confirm live DTV channel lock across local VHF-High (Channels 7–13, `174–216 MHz`) and UHF (Channels 14–36, `470–608 MHz`) broadcasts.

### 3.3 Test Consolidation & `./Testing Strategy.md` Inventory Sync

- [x] **Consolidate CLI & Geometry Self-Checks Inside Existing Pipeline:** Standardize `parse_args()` (`exit 0` on `-h`/`--help`; `exit 2` on unrecognized `-` flags, `>1` positional args, or empty `OUT_PATH`) and `verify_shape()` (`Solids == 1`, `Shells == 1`, `isValid() == True`, `±0.1 mm` bbox, `±2%` volume) uniformly across the 9 existing scripts in `python/`, keeping `./bt4v_generate_all.sh` as the sole automated verification runner (creating zero standalone test scripts or `tests/` directories and keeping `stl/` untracked in git).
- [x] **Synchronize `./Testing Strategy.md` & Companion Docs to `v0.4.0`:** Update `./Testing Strategy.md` (`v0.3.0` → `v0.4.0`) version headers, canonical 9-generator / 7-STL / 2-PNG / 4-step physical workflow inventory, and `§3.1–§3.4` acceptance criteria—alongside `ASSEMBLY.md`, `BT4-V BOM.md`, `README.md`, and `Bugs.md`—to reflect `v0.4.0` dimensions, `3.0 mm` THHN window-stripping, `M3` spine joints, offset `M4` clamps, free-hanging balun + zip-tie strain relief, and `700 × 500 mm` top-pane window fit.

---

## Section 4: Exit Codes

Per `Requirements.md` §12.1, §12.2, §13.1, and §16.3, all 9 Python generators (`python/bt4v_*.py`) and `bt4v_generate_all.sh` enforce strict POSIX exit codes:

| Exit Code | Classification | Trigger Conditions & Contract Alignment |
|---|---|---|
| **`0`** | **Success** | Generator or `bt4v_generate_all.sh` completed cleanly (`Solids == 1`, `Shells == 1`, `isValid() == True`, bbox within `±0.1 mm`, volume within `±2%`, non-empty STL or exact-dimension `>10 kB` PNG written), or `-h` / `--help` displayed usage text. |
| **`1`** | **Execution / Geometry / Export Failure** | FreeCAD CSG boolean failure, multi-solid/multi-shell or invalid shape, bbox or volume outside `Requirements.md` §16.3 tolerances, unwritable output path, missing/empty/undersized PNG or STL deliverable, or missing `FREECAD_CMD` / `PYTHON_CMD` binary. |
| **`2`** | **CLI Parameter / Argument Error** | Unrecognized CLI option flag (`-*`), more than 1 positional `[output_path]` argument, or empty/whitespace `output_path` / `OUT_PATH` override. *(Currently complete in `bt4v_preview.py`; `v0.4.0` implementation aligns `>1` positional arg and empty `OUT_PATH` `exit 2` guards across all 7 FreeCAD generators and `bt4v_drawing.py`.)* |

---

## Section 5: Security

- **Wire Cutting, Window-Stripping & Deburring Safety:** Wear eye protection when cutting and bending `3.0 mm` OD 12 AWG solid copper THHN wire to guard against spring-back and flying offcuts. Use a calibrated 12 AWG stripper or utility blade carefully when opening the `10–12 mm` contact windows so the `2.05 mm` copper core is not nicked or weakened, and deburr all wire ends before snapping arms into C-clip backing struts.
- **Passive Electrical, THHN Crossover Insulation & Power-Line Safety:** BT4-V is a passive receive-only indoor window antenna using a commercial RCA VH101R `300:75 Ω` transformer. Retaining intact `3.0 mm` THHN PVC/nylon insulation outside the 10 clamp windows provides secondary dielectric insulation across both Phase Crossover Spacers (`≥5.0 mm` physical barrier). Never mount or route the antenna or RG6 coax near overhead power lines or mains wiring.
- **Window Top-Pane Suspension & Coax Strain-Relief Safety:** Suspend the `~205 g` antenna through **both** `Ø5.0 mm` Top Hanging Cap eyelets using suction-cup hooks, nylon monofilament, or picture cord rated for **`≥1 kg`** (`~5×` safety factor), and always secure the 75 Ω RG6 coaxial downlead to the lower spine (`5.0 × 2.2 mm` zip-tie slots on the Center Feed Hub and Bay Brackets) so cable weight cannot pull on the free-hanging balun leads or dislodge window hooks.
- **Headless Execution & Snap FreeCAD `/tmp` Confinement:** Execute all CAD builds headlessly via `bt4v_generate_all.sh` (`set -euo pipefail`, no GUI dependencies). Because Snap-confined FreeCAD (`/snap/bin/freecad.cmd`) cannot read or write system `/tmp`, all default builds and custom `OUT_PATH` / `[output_path]` verification runs must target paths inside the repository workspace or `$HOME` (e.g., `$HOME/bt4v-verify`).

---

## Section 6: Dependencies

Comparison of `Requirements.md` §16.2 minimum requirements against the verified local Linux build environment:

| Dependency | `Requirements.md` §16.2 Minimum | Verified Local Environment | Role in BT4-V Pipeline |
|---|---|---|---|
| **FreeCAD** | `>= 0.20` (`Part`, `Mesh` APIs) | `1.1.4` (`/snap/bin/freecad.cmd`, Rev `44227 +813`) | Headless parametric 3D CSG solid modelling, manifold/volume verification, and STL mesh export |
| **Python** | `>= 3.8` | `3.12.3` (`/usr/bin/python3`) | Parametric geometry math, CLI validation, and Pillow rendering scripts |
| **Pillow (`PIL`)** | `>= 9.0` | `10.2.0` | Rendering `BT4-V 2D Drawing.png` (`2200 × 1500`) and `BT4-V Parts Preview.png` (`1800 × 800`) |
| **System Fonts** | `DejaVu Sans` / `DejaVu Sans Bold` | Installed (`/usr/share/fonts/truetype/dejavu/`) | Crisp engineering typography across drawing tables, callouts, and title blocks |
| **POSIX Bash** | `>= 5.0` | GNU Bash `5.2.21(1)-release` | Headless build orchestration and output size/existence gating (`bt4v_generate_all.sh`) |

---

## Section 7: Non-Functional Requirements

- **Parametric Headless Determinism:** All 7 printable STL meshes (`stl/BT4V_*.stl`, git-ignored per `.gitignore`) and both PNG deliverables are generated deterministically from `python/bt4v_*.py` via `./bt4v_generate_all.sh` with zero manual GUI interaction and zero hand-edited meshes.
- **Manifold & Dimensional Tolerances:** Every CAD part must evaluate to `Solids == 1`, `Shells == 1`, and `isValid() == True`, matching `Requirements.md` §16.3 nominal bounding boxes within **`±0.1 mm`** per axis and nominal solid volumes within **`±2%`**.
- **`180 × 180 mm`+ Zero-Support Flat FDM Printability:** Shortening `BT4V_Bowtie_Backing.stl` to **`164.0 × 12.0 × 8.0 mm`** allows every part in the 7-STL catalog to print flat with **zero support material** on compact **`180 × 180 mm`**, standard `220 × 220 mm`, and `235 × 235 × 250 mm` build plates without diagonal rotation (`0.4 mm` nozzle, `0.2 mm` layer height, `3` perimeters, `30%` gyroid or grid infill).
- **Compact `700 × 500 mm` Top-Pane Envelope & Structural Rigidity (`~205 g`):** At `198,600 mm³` (`~205 g` printed mass across 34 parts), the 7-joint `M3`-bolted flanged I-beam spine and 24 interlocking C-clip backing struts hold all 16 insulated THHN whisker arms rigid at `25.5°` (VHF) and `32.5°` (UHF) within a **`674.2 × 470.0 mm`** envelope that clears `500 mm` mid-window sash locks and lower insect screens.
- **UV & Sunny-Window Thermal Durability:** PETG or ASA is specified for production arrays hung behind sunlit glass to resist UV degradation and thermal creep under `M4`/`M3` clamping loads; PLA is supported for `BT4V_Fit_Coupon.stl` bench calibration and shaded indoor windows.
