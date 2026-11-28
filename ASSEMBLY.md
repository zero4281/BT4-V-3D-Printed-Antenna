# BT4-V 3D Printed Antenna — Assembly Guide & Build Instructions

**Version:** 0.4.0  
**Project:** BT4-V 3D Printed Antenna  
**Primary Output:** Complete physical assembly, THHN window-stripping, wiring, and compact top-pane window installation guide  

---

## Table of Contents

1. [Overview & Prerequisites](#1-overview--prerequisites)
2. [Print Quantities & Slicing Settings](#2-print-quantities--slicing-settings)
3. [Step 1: Pre-Print Tolerance Verification (Fit Coupon)](#3-step-1-pre-print-tolerance-verification-fit-coupon)
4. [Step 2: Whisker Cutting, Apex Stripping & Bending](#4-step-2-whisker-cutting-apex-stripping--bending)
5. [Step 3: Full-Length Bowtie Backing Strut Installation](#5-step-3-full-length-bowtie-backing-strut-installation)
6. [Step 4: Modular M3 Spine Assembly](#6-step-4-modular-m3-spine-assembly)
7. [Step 5: Phase Line Dry-Fit, Window Stripping & Crossover Installation](#7-step-5-phase-line-dry-fit-window-stripping--crossover-installation)
8. [Step 6: Whisker Clamping, Free-Hanging Balun & Coax Strain Relief](#8-step-6-whisker-clamping-free-hanging-balun--coax-strain-relief)
9. [Step 7: Top-Pane Window Installation & Channel Scan](#9-step-7-top-pane-window-installation--channel-scan)
10. [Troubleshooting, Safety & Maintenance](#10-troubleshooting-safety--maintenance)

---

## 1. Overview & Prerequisites

The **BT4-V** (`v0.4.0`) is an ultra-lightweight (`~205 g` printed production set), horizontally polarised (`0°` tilt), 4-bay bowtie digital television (DTV) antenna with integrated VHF-High coverage across **RF Channels 7–36** (`174–216 MHz` VHF-High and `470–608 MHz` UHF).

Engineered specifically to hang inside a compact **`700 × 500 mm` (`70 × 50 cm`) upper window pane**, the assembled array measures **`674.2 mm wide × 470.0 mm tall`** (`67.4 × 47.0 cm`), hanging completely above a `500 mm` mid-window sash lock and completely clear of lower-pane metallic insect screens. It combines a **7-joint `M3`-bolted modular vertical spine** at an exact **`105.0 mm` bay pitch**, **24 interlocking `164.0 mm` C-clip backing struts** supporting **`3.0 mm` OD insulated 12 AWG THHN wire**, **tangent-offset `M4 × 20 mm` bare-copper saddle clamps**, and a **free-hanging commercial RCA VH101R matching transformer** with integrated lower-spine RG6 zip-tie strain relief.

### Required Tools & Materials
- **3D Printer:** Minimum build plate **`180 × 180 mm`** (also fits `220 × 220 mm` and `235 × 235 × 250 mm` beds flat without diagonal rotation).
- **Filament:** **PETG or ASA** (recommended for sunny window exposure) or **PLA** (calibration coupon and shaded/low-sun indoor windows).
- **Wire:** **12 AWG solid copper THHN/THWN building wire** with a caliper-verified **`3.0 mm` insulated OD** and **`2.05 mm` bare copper core** — approximately **`4.9 metres`** total. *(Keep THHN insulation intact; strip only localized `10–12 mm` contact windows.)*
- **Terminal Clamping Hardware (`M4`):** `10 × M4 × 20 mm` Phillips round/pan-head machine screws, `10 × M4` flat washers (`~9.0 mm` OD), and `10 × M4` hex nuts.
- **Modular Spine Hardware (`M3`):** `2 × M3 × 14 mm` (or `16 mm`) Phillips round/pan-head machine screws + `5 × M3 × 20 mm` Phillips round/pan-head machine screws + `7 × M3` hex nuts *(plus optional `M3` flat washers and 1–2 spare sets)*.
- **Balun:** Commercial **RCA Outdoor Matching Transformer (`VH101R`)**, `300:75 Ω` (4:1), `20.5 mm` max cone OD with `M4`-compatible fork/spade lugs.
- **Strain Relief & Feedline:** `2–3` nylon zip-ties (`≤4.8 × 1.8 mm` strap), standard 75 Ω RG6 coaxial cable with male F-connectors, and suction-cup window hooks or hanging cord rated **`≥1 kg`**.
- **Hand Tools:** Wire cutters, 12 AWG wire strippers / precision utility blade, needle-nose pliers, Phillips screwdriver (`#1` and `#2`), metric ruler/tape measure, fine-tip marker, and safety glasses.

---

## 2. Print Quantities & Slicing Settings

Generate or verify the STL files in `stl/` via `./bt4v_generate_all.sh`. Every part prints **flat on the build plate with zero support material** using a `0.4 mm` nozzle, `0.2 mm` layer height, `3` perimeters, and `30%` gyroid or grid infill (`198,600 mm³` total CAD solid volume, `~205 g` sliced production set).

| Part Name | STL File | Qty Required | Extents (X × Y × Z mm) | Nominal Volume | Slicing & Orientation Notes |
|---|---|---|---|---|---|
| **Center Feed Hub** | `BT4V_Center_Feed.stl` | **1** | `40.0 × 18.0 × 85.0` | `24,000 mm³` | Print flat on rear (`-Y`) face; slim `18.0 mm` body, 0 supports. |
| **Whisker Bay Bracket** | `BT4V_Bay_Bracket.stl` | **4** | `50.0 × 18.0 × 40.0` | `19,000 mm³` | Print flat on rear (`-Y`) face; 3 perimeters, 30% gyroid/grid infill. |
| **Spine Segment** | `BT4V_Spine_Segment.stl` | **2** | `30.0 × 14.0 × 85.0` | `15,500 mm³` | Print flat on rear (`-Y`) face; `75.0 mm` active span + `10.0 mm` tenon. |
| **Phase Crossover Spacer** | `BT4V_Phase_Crossover.stl` | **2** | `35.0 × 12.0 × 30.0` | `6,100 mm³` | Print flat; 3 perimeters, 30% infill, 0 supports. |
| **Full-Length Bowtie Backing Strut** | `BT4V_Bowtie_Backing.stl` | **24** | `164.0 × 12.0 × 8.0` | `2,000 mm³` | Print flat on base; fits `180×180+ mm` beds (1/arm UHF [8], 2/arm VHF [16]). |
| **Top Hanging Cap** | `BT4V_Hanging_Cap.stl` | **1** | `44.0 × 18.0 × 30.0` | `7,400 mm³` | Print flat on rear (`-Y`) face; 3 perimeters, 30% infill. |
| **Fit Calibration Coupon** | `BT4V_Fit_Coupon.stl` | **1** *(Optional)* | `90.0 × 50.0 × 10.0` | `26,500 mm³` | Print first to calibrate all 6 `v0.4.0` wire, joint, and fastener stations. |

---

## 3. Step 1: Pre-Print Tolerance Verification (Fit Coupon)

1. Print `stl/BT4V_Fit_Coupon.stl` first using your chosen filament and print profile.
2. **Station 1 — THHN Friction Channels (`2.9, 3.0, 3.1, 3.2 mm × 3.0 mm` deep):** Test an unstripped piece of `3.0 mm` OD 12 AWG THHN wire. Confirm clean seating in the `3.2 mm` open routing width.
3. **Station 2 — THHN C-Clip Snap Channels (`2.35, 2.45, 2.55 mm` mouths over `Ø3.15 mm` cavity):** Press `3.0 mm` OD insulated THHN wire through the `2.45 mm` snap throat (matching `BT4V_Bowtie_Backing.stl`) and confirm firm snap retention with zero rattle.
4. **Station 3 — `M4` Clamping Stack & Stepped `1.5 mm` Saddle:** Verify an `M4 × 20 mm` screw passes smoothly through the `Ø4.3 mm` hole, an `M4` hex nut seats flush in the `7.2 mm AF × 3.5 mm` anti-rotation pocket, and a stripped `2.05 mm` bare-copper sample sits proud (`+0.55 mm`) on the tangent `1.5 mm` saddle under an `~9.0 mm` OD `M4` flat washer.
5. **Station 4 — `M3` Spine Interlock Joint:** Test-fit the `12.0 × 8.0 × 10.0 mm` tenon and mortise sample with an `M3` screw through the `Ø3.3 mm` cross-bolt holes and an `M3` hex nut seated in the `5.7 mm AF × 2.8 mm` rear pocket.
6. **Station 5 — Center-Feed Lug & Phase Pitch (`19.0 mm` `M4` Posts + `25.0 mm` Grooves):** Check that your **RCA VH101R** fork/spade lugs slide cleanly under `M4` washers at `19.0 mm` bolt pitch alongside `25.0 mm` phase-line grooves.
7. **Station 6 — Backing Strut Root Socket (`4.2 × 6.2 × 4.2 mm`):** Verify snug engagement of a `4.0 × 6.0 × 4.0 mm` backing-strut root tenon (print a single test strut if desired).
8. If fitment is overly tight or loose, adjust slicer XY hole/contour compensation or flow rate and re-verify before printing the 34-part production batch.

---

## 4. Step 2: Whisker Cutting, Apex Stripping & Bending

> **Important Insulation Rule:** **Keep the `3.0 mm` THHN PVC/nylon jacket ON** everywhere except the localized `10–12 mm` bare-copper clamping windows. Intact THHN insulation provides positive C-clip snap grip inside the backing struts, prevents copper oxidation, and adds secondary crossover insulation, while the element lengths below are already calibrated for the THHN dielectric velocity factor.

1. **Cut all 10 wire lengths** from `3.0 mm` OD 12 AWG solid copper THHN wire (`~4.9 m` total) while wearing eye protection, and deburr all cut ends:
   - **4 × VHF-High Whiskers (Bays 1 & 4):** Cut **4 lengths at `676 mm` each** (`333 mm` per arm + `10 mm` center apex wrap).
   - **4 × UHF Whiskers (Bays 2 & 3):** Cut **4 lengths at `360 mm` each** (`175 mm` per arm + `10 mm` center apex wrap).
   - **2 × Spine Phase Lines:** Cut **2 straight lengths at `370 mm` each** *(leave fully insulated for now; you will dry-fit and mark their 5 clamp windows directly on the spine in Step 5)*.
2. **Strip Whisker Midpoint Apex Windows:**
   - Measure to the exact midpoint of each of the 8 whisker wires (`338 mm` on VHF; `180 mm` on UHF) and strip a **`10–12 mm` window** of insulation down to the `2.05 mm` bare copper conductor. Take care not to nick or score the solid copper core.
3. **Form V-Whisker Flare Angles (`0°` Horizontal Plane):**
   - Bend the stripped midpoint of each whisker cleanly around an `M4` screw shank so both arms lie flat in one plane (`0°` out-of-plane tilt):
     - **VHF-High Whiskers (4 pcs, Bays 1 & 4):** Bend to a **`25.5°` included flare angle** (`333 mm` arms from apex to tip, **`147 mm`** tip-to-tip tine spread, **`674.2 mm`** true assembled bay width).
     - **UHF Whiskers (4 pcs, Bays 2 & 3):** Bend to a **`32.5°` included flare angle** (`175 mm` arms from apex to tip, **`98 mm`** tip-to-tip tine spread, **`361.0 mm`** true assembled bay width).

---

## 5. Step 3: Full-Length Bowtie Backing Strut Installation

1. Gather the **24 printed `BT4V_Bowtie_Backing.stl` struts** (`164.0 mm` overall length = `160.0 mm` active span + `4.0 × 6.0 × 4.0 mm` `-X` root tenon, with a `4.2 × 6.2 × 4.2 mm` `+X` tip mortise).
2. **UHF Whiskers — Bays 2 & 3 (`8` arms @ `175 mm` each):**
   - Snap **`1` backing strut** onto each insulated `3.0 mm` THHN UHF arm (`8` struts total), orienting the male `4.0 mm` root tenon inward toward the stripped apex. Together with the `~15 mm` guided inside the Bay Bracket wing channel, one `160 mm`-active strut supports the entire `175 mm` UHF arm to its tip (`361.0 mm` overall span).
3. **VHF-High Whiskers — Bays 1 & 4 (`8` arms @ `333 mm` each):**
   - Daisy-chain **`2` backing struts** per arm (`16` struts total) by pressing the outer strut's `4.0 mm` male root tenon (`-X`) firmly into the inner strut's `4.2 mm` female tip mortise (`+X`).
   - Snap each interlocked pair onto an insulated `3.0 mm` THHN VHF arm with the inner root tenon facing the apex (`674.2 mm` true tip-to-tip assembled width, clearing a `700 mm` window frame by `12.9 mm` per side).
4. **Verify Retention:** Confirm the `3.0 mm` THHN jacket is seated completely past the `2.45 mm` snap throat into the `Ø3.15 mm` circular cavity along every arm, locking exact `25.5°` / `32.5°` flare angles with zero sag or droop.

---

## 6. Step 4: Modular M3 Spine Assembly

1. Lay out the **8 central spine components** vertically from top (`+Z`) to bottom (`-Z`), establishing an exact **`105.0 mm` center-to-center pitch** between all adjacent bays (`315.0 mm` active 4-bay span, `390.0 mm` spine-only height):
   - **Top Hanging Cap** (`BT4V_Hanging_Cap.stl` — top sits `+45.0 mm` above Bay 1 center, tucked `32.5 mm` below Bay 1's upper VHF tips)
   - **Bay Bracket 1** (VHF-High, top — center at `Z = +157.5 mm`)
   - **Spine Segment 1** (`75.0 mm` active span between Bays 1 & 2)
   - **Bay Bracket 2** (UHF, upper-center — center at `Z = +52.5 mm`)
   - **Center Feed Hub** (`75.0 mm` active slim `18.0 mm` hub between Bays 2 & 3 — electrical feed midpoint at `Z = 0.0 mm`)
   - **Bay Bracket 3** (UHF, lower-center — center at `Z = -52.5 mm`)
   - **Spine Segment 2** (`75.0 mm` active span between Bays 3 & 4)
   - **Bay Bracket 4** (VHF-High, bottom — center at `Z = -157.5 mm`)
2. Slide each component's `+Z` male tenon (`12.0 × 8.0 × 10.0 mm`) fully into the adjacent upper component's `-Z` female mortise socket so all front wire-channel faces (`+Y`) align flush.
3. **Bolt All 7 Spine Interlock Joints (`M3` Hardware):**
   - Press **`7 × M3` hex nuts** into the rear (`-Y`) `5.7 mm` across-flats anti-rotation pockets and drive the Phillips round/pan-head `M3` screws from the front (`+Y`) through the `Ø3.3 mm` clearance holes *(adding optional `M3` flat washers under screw heads if desired)*:
     - **2 × `M3 × 14 mm` (or `16 mm`) screws:** Install at the **2 Spine Segment bottom mortise joints** (`14.0 mm` body depth, `2.2 mm` deep nut pockets — directly above Bay 2 and above Bay 4).
     - **5 × `M3 × 20 mm` screws:** Install at the **5 `18.0 mm`-deep mortise joints** (`2.8 mm` deep nut pockets — Top Hanging Cap, Bay Bracket 1, Bay Bracket 2, Center Feed Hub, and Bay Bracket 3).
   - Confirm adjacent bay clamping centers measure **`105.0 mm`** apart (`15.0 + 75.0 + 15.0 = 105.0 mm`).

---

## 7. Step 5: Phase Line Dry-Fit, Window Stripping & Crossover Installation

1. **Snap On Crossover Spacers:** Clip the **2 Phase Crossover Spacers** (`BT4V_Phase_Crossover.stl`) onto the `20.0 × 30.0 mm` recessed mid-span waists of **Spine Segment 1** (between Bays 1–2) and **Spine Segment 2** (between Bays 3–4).
2. **Dry-Fit & Mark the 5 Stripped Windows In-Situ:**
   - Straighten both **`370 mm` THHN phase wires** and press them into the `25.0 mm`-pitch (`X = ±12.5 mm`, `3.2 × 3.0 mm`) vertical front channels, routing one wire through the front diagonal channel and the other through the rear transition slots/diagonal channel of each Phase Crossover Spacer so the two lines transpose `180°` between Bays 1–2 and between Bays 3–4.
   - Center both wires vertically so equal `~12–15 mm` insulated tails extend past Bay 1 (`+Z`) and Bay 4 (`-Z`).
   - With both wires seated through the crossovers, use a fine-tip marker to mark the exact **`10 mm` stepped clamping saddles** (`1.5 mm` groove depth) at all **5 clamping stations** along each wire:
     - **Bay 1:** `Z = +157.5 mm`
     - **Bay 2:** `Z = +52.5 mm`
     - **Center Feed Hub:** `Z = 0.0 mm` (`Z = 37.5 mm` local hub midpoint)
     - **Bay 3:** `Z = -52.5 mm`
     - **Bay 4:** `Z = -157.5 mm`
   - *(Why dry-fit first: Each `180°` diagonal crossover path consumes slightly more wire length than a straight vertical run; marking directly on the assembled spine guarantees the outer Bay 1 and Bay 4 windows land squarely on their `1.5 mm` saddles.)*
3. **Open `10–12 mm` Bare-Copper Contact Windows & Re-Seat:**
   - Lift each phase wire out, carefully strip the **`10–12 mm` insulation windows** at your 5 marks down to `2.05 mm` bare copper **without cutting the continuous wire** and **leaving `3.0 mm` THHN insulation completely intact everywhere else** (especially inside both Phase Crossover Spacers).
   - Re-route both continuous phase wires back into the `X = ±12.5 mm` spine grooves and crossover channels, confirming that every stripped `2.05 mm` bare-copper window sits `+0.55 mm` proud atop its `1.5 mm` clamping saddle and that crossing insulated wires maintain **`≥5.0 mm`** (`6.0 mm` nominal) solid dielectric isolation inside both crossover spacers.

---

## 8. Step 6: Whisker Clamping, Free-Hanging Balun & Coax Strain Relief

1. **Seat Whisker Assemblies into Bay Brackets 1–4:**
   - Place the **2 VHF whisker assemblies** into **Bay 1** (top) and **Bay 4** (bottom), and the **2 UHF whisker assemblies** into **Bay 2** and **Bay 3** (center).
   - Plug the `4.0 × 6.0 × 4.0 mm` inner root tenons of the upper and lower backing struts firmly into the **4 lateral `4.2 × 6.2 × 4.2 mm` wing sockets** on each Bay Bracket, while wrapping each stripped `10–12 mm` bare-copper whisker apex onto the rounded tangent seat (`X = ±9.5 mm`) directly alongside the stripped bare-copper phase wire on the `1.5 mm` saddle.
2. **Tighten Tangent-Offset `M4` Bay Clamps (`8` Sets):**
   - Seat **`8 × M4` hex nuts** into the rear `7.2 mm AF × 3.5 mm` anti-rotation pockets on Bays 1–4.
   - Insert **`8 × M4 × 20 mm` Phillips round/pan-head screws** with **`M4` flat washers (`~9.0 mm` OD)** from the front (`+Y`) through the offset **`X = ±9.5 mm` (`19.0 mm` pitch)** `Ø4.3 mm` clearance holes and tighten firmly.
   - Confirm each `Ø9.0 mm` washer (`X = ±5.0..14.0 mm`) clamps squarely across both the continuous stripped phase wire (`X = ±11.5..13.5 mm`) and the tangent bare-copper whisker apex without the phase wire obstructing the `M4` screw shank.
3. **Mount the Free-Hanging RCA VH101R Matching Transformer (`2` Sets):**
   - Seat the remaining **`2 × M4` hex nuts** into the rear pockets of the slim `18.0 mm` **Center Feed Hub** (`X = ±9.5 mm, Z = 37.5 mm` local midpoint) and start **`2 × M4 × 20 mm` Phillips round/pan-head screws + `M4` flat washers** from the front.
   - Slide the two fork/spade lugs of the **RCA VH101R** (`300:75 Ω`, `20.5 mm` max cone OD) under the `M4` flat washers alongside the stripped phase-line windows on the `1.5 mm` saddles, and tighten securely so each washer clamps the fork lug and bare copper phase wire metal-to-metal.
   - Let the `20.5 mm` cone-shaped transformer body and downward F-connector **hang freely in front (`+Y`) of the spine** (no recessed pocket is used, and the cone hangs `~120+ mm` clear above the `500 mm` window sash lock).
4. **Connect RG6 Coax & Anchor Lower-Spine Strain Relief:**
   - Thread your **75 Ω RG6 coaxial cable** onto the downward F-connector of the free-hanging RCA VH101R.
   - Form a small, gentle slack loop from the F-connector back against the lower spine so **zero cable tension** pulls on the balun's twin-lead wires, then anchor the RG6 cable to the spine using **`2–3` nylon zip-ties (`≤4.8 × 1.8 mm`)** passed through the **`5.0 × 2.2 mm` strain-relief slots** on the lower Center Feed Hub (`Z ≈ 16 mm`) and Bay Brackets 3 & 4 (`X = 0, Z ≈ 23 mm`).

---

## 9. Step 7: Top-Pane Window Installation & Channel Scan

1. **Dual-Point Top-Pane Suspension:** Attach window suction-cup hooks, nylon monofilament, or picture cord (**rated `≥1 kg`**) through **both `Ø5.0 mm` eyelets** (`30.0 mm` spacing) on the Top Hanging Cap. Because the Hanging Cap sits tucked **`32.5 mm` below** Bay 1's upper VHF whisker tips, center suction-cup hooks add **zero extra vertical height** above the array.
2. **Verify `700 × 500 mm` (`70 × 50 cm`) Upper-Pane Clearances:**
   - Hang the flat rear (`-Y`) face of the **`674.2 × 470.0 mm`** (`67.4 × 47.0 cm`) array inside the upper window pane facing your local broadcast towers.
   - Confirm **`~12.9 mm` lateral clearance per side** inside a `700 mm` window frame, **`30.0 mm` vertical clearance** above a protruding mid-window sash lock at `500 mm`, and **complete physical separation above any lower-pane metallic insect screen** *(if your window has a full-height metal insect screen covering the upper pane as well, remove the screen or space the antenna `≥0.5 m` back from it to avoid RF attenuation)*.
3. **Tuner Connection & Channel Scan:** Connect the RG6 coaxial downlead to your TV or ATSC tuner `ANT IN` port and run a full digital channel scan to lock in **VHF-High (Channels 7–13, `174–216 MHz`)** and **UHF (Channels 14–36, `470–608 MHz`)** broadcasts.

---

## 10. Troubleshooting, Safety & Maintenance

- **Weak VHF-High Reception (Ch 7–13):** Verify Bays 1 and 4 use the full `676 mm` THHN cuts (`333 mm` arms) locked at `25.5°` (`147 mm` tine spread, `674.2 mm` overall span) by two daisy-chained `164 mm` backing struts per arm.
- **High VSWR / Weak UHF Reception (Ch 14–36):** Confirm all 10 `M4 × 20 mm` clamps tighten bare `2.05 mm` copper directly against bare copper/balun lugs on the `1.5 mm` saddles (make sure no unstripped PVC/nylon jacket is pinched under the `M4` washers) and verify both Phase Crossover Spacers transpose the phase lines `180°` between Bays 1–2 and Bays 3–4.
- **Balun Lead Strain:** Never let the RG6 coaxial cable hang unsupported from the free-hanging RCA VH101R; always keep at least two zip-ties tight through the `5.0 × 2.2 mm` lower-spine strain-relief slots.
- **Sunny Window Thermal Care & Electrical Safety:** Print production parts in **PETG or ASA** if the window receives direct sunlight. Keep all antenna elements and coaxial runs strictly indoors and well away from mains wiring or overhead power lines.
