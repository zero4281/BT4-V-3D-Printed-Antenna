# BT4-V 3D Printed Antenna — Software & Hardware Requirements

**Version:** 0.4.0  
**Date:** November 2026  
**Project:** BT4-V 3D Printed Antenna  
**Primary Output:** FreeCAD-generated STL parts, 2D technical drawing, part preview rendering, assembly guide, and bill of materials  

---

## Table of Contents

1. [Overview](#1-overview)
2. [Project Structure](#2-project-structure)
3. [Authoritative Input Data](#3-authoritative-input-data)
4. [System Architecture & RF Design](#4-system-architecture--rf-design)
5. [Center Feed Hub Generator (bt4v_center_feed.py)](#5-center-feed-hub-generator-bt4v_center_feedpy)
6. [Whisker Bay Bracket Generator (bt4v_bay_bracket.py)](#6-whisker-bay-bracket-generator-bt4v_bay_bracketpy)
7. [Spine Segment Generator (bt4v_spine_segment.py)](#7-spine-segment-generator-bt4v_spine_segmentpy)
8. [Phase Crossover Spacer Generator (bt4v_phase_crossover.py)](#8-phase-crossover-spacer-generator-bt4v_phase_crossoverpy)
9. [Full-Length Bowtie Backing Strut Generator (bt4v_bowtie_backing.py)](#9-full-length-bowtie-backing-strut-generator-bt4v_bowtie_backingpy)
10. [Top Hanging Cap Generator (bt4v_hanging_cap.py)](#10-top-hanging-cap-generator-bt4v_hanging_cappy)
11. [Fit Coupon Generator (bt4v_fit_coupon.py)](#11-fit-coupon-generator-bt4v_fit_couponpy)
12. [Drawing & Preview Generators](#12-drawing--preview-generators)
13. [Build Orchestration (bt4v_generate_all.sh)](#13-build-orchestration-bt4v_generate_allsh)
14. [Assembly, Wiring & Installation (ASSEMBLY.md)](#14-assembly-wiring--installation-assemblymd)
15. [Bill of Materials (BT4-V BOM.md)](#15-bill-of-materials-bt4-v-bommd)
16. [Non-Functional Requirements](#16-non-functional-requirements)
17. [Out of Scope](#17-out-of-scope)
18. [Revision History](#18-revision-history)

---

## 1. Overview

**BT4-V** is a high-performance, 4-bay bowtie digital television (DTV) antenna with integrated VHF-High coverage (RF Channels 7–36), engineered for 3D-printed fabrication and compact indoor window top-pane suspension.

The antenna combines:
- **Four co-phased bowtie bays** arranged vertically along a modular 3D-printed spine at an exact **105.0 mm** center-to-center pitch (`315.0 mm` active 4-bay span).
- **Compact `70 × 50 cm` Top-Pane Window Envelope:** True overall physical dimensions of **674.2 mm wide × 470.0 mm tall** (`67.4 × 47.0 cm`), allowing the complete array to hang strictly inside a `700 × 500 mm` upper window pane completely clear of mid-window sash locks and lower-pane metallic insect screens.
- **Strictly horizontal polarisation (0° tilt across all elements)**, eliminating cross-polarisation loss.
- **Dual-band coverage (Channels 7–36):** The inner two bays (Bays 2 and 3) are tuned for broadband 300 Ω UHF reception (470–608 MHz, channels 14–36), while the outer two bays (Bays 1 and 4, top and bottom) feature extended whiskers tuned for VHF-High reception (174–216 MHz, channels 7–13), calibrated for **3.0 mm OD insulated 12 AWG THHN copper wire**.
- **Full-Length Bowtie Backing Struts:** Continuous 3D-printed C-clip snap-fit interlocking backing struts (`164.0 mm` overall, `160.0 mm` active span) running behind every insulated V-whisker arm from bay bracket root to wire tip (1 strut per `175 mm` UHF arm; 2 daisy-chained struts per `333 mm` VHF arm), permanently locking exact flare angles (`32.5°` UHF, `25.5°` VHF) and eliminating gravity sag, droop, or vibration.
- **Free-Hanging RCA VH101R Matching Transformer & Spine Strain Relief:** A commercial 300:75 Ω outdoor matching transformer (`20.5 mm` max cone OD, 4:1 balun) attaches via its fork/spade lugs directly to the slim `18.0 mm` Center Feed Hub's `M4 × 20 mm` terminals and hangs freely in front of the spine (no recessed housing pocket required), while integrated lower-spine zip-tie strain-relief slots carry 100% of the 75 Ω RG6 coaxial feedline weight.

BT4-V delivers +6 to +8 dBi forward gain across UHF and +3 to +4 dBi across VHF-High in an ultra-lightweight (~205 g printed mass), flat, modular form factor. Detailed build instructions and material inventories are provided in `ASSEMBLY.md` and `BT4-V BOM.md`.

---

## 2. Project Structure

```
BT4-V-Antenna/
├── README.md                         # Project overview and quick-start guide
├── Requirements.md                   # This document — authoritative functional baseline
├── Plan.md                           # Implementation plan and task tracking
├── Testing Strategy.md               # Verification procedures and test baselines
├── Bugs.md                           # Issue tracker
├── ASSEMBLY.md                       # Step-by-step physical assembly & build guide
├── BT4-V BOM.md                      # Bill of materials and hardware stack
├── Update.md                         # Gap assessment and migration tracking
├── bt4v_generate_all.sh              # Headless build orchestrator
│
├── BT4-V 2D Drawing.png              # Generated technical drawing
├── BT4-V Parts Preview.png           # Generated 3D part rendering preview
│
├── python/                           # FreeCAD and Pillow generators
│   ├── bt4v_center_feed.py           # Slim center feed hub with M4 feed terminals
│   ├── bt4v_bay_bracket.py           # Whisker mounting bracket (Bays 1–4)
│   ├── bt4v_spine_segment.py         # Interlocking modular vertical spine struts
│   ├── bt4v_phase_crossover.py       # Phase-line crossover insulator / guide
│   ├── bt4v_bowtie_backing.py        # Full-length interlocking bowtie backing strut
│   ├── bt4v_hanging_cap.py           # Top hanging cap with suspension eyelets
│   ├── bt4v_fit_coupon.py            # Pre-print tolerance and snap-fit coupon
│   ├── bt4v_drawing.py               # 2D technical drawing generator (Pillow)
│   └── bt4v_preview.py               # 3D part preview generator (Pillow)
│
└── stl/                              # Generated 3D printable meshes (git-ignored)
    ├── BT4V_Center_Feed.stl
    ├── BT4V_Bay_Bracket.stl
    ├── BT4V_Spine_Segment.stl
    ├── BT4V_Phase_Crossover.stl
    ├── BT4V_Bowtie_Backing.stl
    ├── BT4V_Hanging_Cap.stl
    └── BT4V_Fit_Coupon.stl
```

All build scripts are executed from the repository root. FreeCAD generators write STL files to `stl/` (which must remain untracked/git-ignored). The 2D drawing and preview generators output PNG images to the repository root.

---

## 3. Authoritative Input Data

### 3.1 Frequency & Market Coverage

The BT4-V antenna is engineered for universal broadband digital television (DTV) reception across standard VHF-High and UHF broadcast bands (RF Channels 7–36):

| Service / Band | RF Channel Range | Frequency Range (MHz) | Target Antenna Elements | Nominal Gain | Polarisation |
|---|---|---|---|---|---|
| **VHF-High** | Channels 7–13 | 174–216 MHz | Bays 1 & 4 (VHF Extended Whiskers) | ~3 to 4 dBi | Horizontal (0° tilt) |
| **UHF** | Channels 14–36 | 470–608 MHz | Bays 2 & 3 (UHF Bowtie Whiskers) | ~6 to 8 dBi | Horizontal (0° tilt) |

The antenna operates broadband across all TV channels within Channels 7–36 without requiring location-specific modifications.

### 3.2 Wire Material Specification

- **Conductor & Caliper-Verified Jacket:** 12 AWG solid copper THHN/THWN building wire with a **measured insulated outer diameter (OD) of 3.0 mm** and a standard **bare copper conductor diameter of 2.05 mm**.
- **Insulation Retention Policy:** The **3.0 mm THHN PVC/nylon insulation is kept intact** along the entire length of all 16 whisker arms, inside all 24 C-clip backing struts, along the Spine Segments, and through both Phase Crossover Spacers (providing weather/oxidation protection, positive C-clip snap grip, and secondary crossover insulation).
- **Localized Contact Window Stripping:** Insulation is stripped **only** in short `10–12 mm` contact windows at the 8 whisker apexes and the 10 corresponding clamping stations along the phase lines so the `2.05 mm` bare copper conductors clamp metal-to-metal under the `M4` flat washers.
- **Channel & C-Clip Sizing:**
  - Open routing channels (Spine Segments, Center Feed Hub, Phase Crossover Spacers, and Bay Bracket wing exits) are **3.2 mm wide × 3.0 mm deep** (`+0.2 mm` clearance around `3.0 mm` THHN).
  - Backing-strut C-clip snap channels use a **2.45 mm snap throat** opening into a **Ø3.15 mm circular wire cavity**, tuned specifically for positive snap retention on `3.0 mm` THHN insulation.
  - Clamping terminal saddles (`Z_clamp ± 5.0 mm` on Bay Brackets and Center Feed Hub) step the groove floor up to **1.5 mm deep** in the stripped contact window so `2.05 mm` bare copper protrudes `+0.55 mm` proud of the plastic face for positive washer clamping.
- **Phase Lines:** Two continuous straight lengths of `3.0 mm` OD 12 AWG THHN wire (~**370 mm** cut length each) running vertically along the spine at a constant **25.0 mm** center-to-center pitch (`X = -12.5 mm` and `X = +12.5 mm`).

### 3.3 Fastener & Hardware Baseline

To match standard metric fastener assortments without requiring non-standard `M2.5` hardware or mismatched screw lengths:
- **Electrical Clamping Terminals (10 sets total — 8 on Bay Brackets, 2 on Center Feed Hub):**
  - **Screws:** `10 × M4 × 20 mm` Phillips round/pan-head machine screws (clearance hole **Ø4.3 mm**). All 10 clamping bosses share a uniform **18.0 mm** body depth so a single `20 mm` screw length engages every captured nut cleanly.
  - **Washers & Nuts:** `10 × M4` flat washers (`~9.0 mm` OD) and `10 × M4` hex nuts seated in rear anti-rotation pockets (**7.2 mm across flats × 3.5 mm deep**).
  - **Tangent Offset Clamping Geometry:** Clamping bolt holes are centered at **`X = ±9.5 mm` (`19.0 mm` bolt pitch)**—tangent alongside the straight `X = ±12.5 mm` (`25.0 mm` pitch) vertical phase-line grooves—preventing the continuous straight copper phase wire from obstructing the `M4` bolt holes while keeping both the stripped phase wire (`X = ±11.5..13.5 mm`) and stripped whisker apex completely under the `Ø9.0 mm` `M4` washer (`X = ±5.0..14.0 mm`).
- **Modular Spine Interlock Joints (7 active joints):**
  - Secured by **M3 machine screws/bolts (`Ø3.3 mm` through-hole) with rear captured M3 hex nut pockets (`5.7 mm across flats`)**:
    - **2 × `M3 × 14 mm` (or `M3 × 16 mm`)** screws on the two `14.0 mm` deep Spine Segment mortise joints (`2.2 mm` deep rear hex nut pocket).
    - **5 × `M3 × 20 mm`** screws on the five `18.0 mm` deep Bay Bracket, Center Feed Hub, and Top Hanging Cap mortise joints (`2.8 mm` deep rear hex nut pocket).
    - **7 × `M3` hex nuts** (plus optional `M3` flat washers under screw heads).

### 3.4 Window Envelope & Coordinate Conventions

- **Target Window Top-Pane Envelope:** Must fit strictly inside a **700.0 mm wide × 500.0 mm tall** (`70 × 50 cm`) upper window pane so every element hangs above a protruding mid-window sash lock at `500 mm` and remains completely clear of a lower-pane window insect screen.
- **Units & Coordinates:** All dimensions are in millimetres. Coordinates follow standard FreeCAD convention: `+Z` is vertical along the antenna spine, `+X` is horizontal along the whisker span, and `+Y` is perpendicular to the antenna plane (`+Y` front/wire/balun face, `-Y` rear/nut-pocket face against window glass).

---

## 4. System Architecture & RF Design

### 4.1 Topology, Bay Pitch & Window Envelope

BT4-V is an array of four stacked bowtie dipoles fed with parallel balanced phase lines:
- **Bays:** Numbered 1 to 4 from top to bottom (`Z = +157.5, +52.5, -52.5, -157.5 mm` relative to array center).
- **Unified Vertical Spacing:** Exact **105.0 mm** center-to-center pitch between all adjacent bay brackets:
  - Each Bay Bracket has a **30.0 mm** active vertical body (whisker apex centered at `Z = 15.0 mm`).
  - Outer bay pairs (Bay 1–2 and Bay 3–4) are separated by **75.0 mm** active Spine Segments (`15.0 + 75.0 + 15.0 = 105.0 mm`).
  - Inner bay pair (Bay 2–3) is separated by the **75.0 mm** active Center Feed Hub (`15.0 + 75.0 + 15.0 = 105.0 mm`).
  - **Active 4-Bay Array Span:** `3 × 105.0 mm = 315.0 mm`.
  - **Spine-Only Height:** `390.0 mm` (from bottom of Bay 4 to top of Top Hanging Cap; Hanging Cap top sits at `+45.0 mm` above Bay 1 center, tucked `32.5 mm` lower than Bay 1's upper VHF whisker tips so center suction-cup hooks add zero extra vertical height).
  - **True Overall Tip-to-Tip Height:** **470.0 mm (`47.0 cm`)** including VHF whisker vertical flare (`±73.5 mm` wire, `±77.5 mm` outer strut edge), providing **30.0 mm (`3.0 cm`) vertical clearance** inside a `500 mm` (`50 cm`) top window pane.
- **Polarisation & Gain:** Pure horizontal (`0°` tilt in X-Z plane), bi-directional broadside pattern delivering ~6 to ~8 dBi on UHF and ~3 to ~4 dBi on VHF-High.

### 4.2 Element Dimensions (Calibrated for 3.0 mm THHN Insulation)

| Element | Bays | Arm Length (Apex to Tip) | Cut Length (incl. 10 mm Stripped Apex) | Tine Spread (Tip to Tip) | True Overall Width (incl. Bracket & Struts) | Flare Angle | Backing Struts per Arm |
|---|---|---|---|---|---|---|---|
| **VHF-High Whiskers** | 1 & 4 (Top & Bottom) | **333 mm** | **676 mm** | **147 mm** | **674.2 mm** (`67.4 cm`) | **25.5°** | 2 daisy-chained (16 total) |
| **UHF Whiskers** | 2 & 3 (Center) | **175 mm** | **360 mm** | **98 mm** | **361.0 mm** (`36.1 cm`) | **32.5°** | 1 strut (8 total) |

- **Width Clearance:** At `674.2 mm` true tip-to-tip span across the `50.0 mm` Bay Bracket and two daisy-chained `160.0 mm`-active struts per side (`2 × [25.0 + 320.0 × cos(12.75°)]`), Bays 1 and 4 clear a `700.0 mm` (`70 cm`) window frame with **12.9 mm margin per side**.
- **Impedance & Velocity Factor:** UHF `175 mm` arms account for the `~3.8%` THHN dielectric shortening factor while maintaining `~0.33 λ_eff` broadband ~250–300 Ω bowtie impedance across 470–608 MHz to match the 4:1 (`300:75 Ω`) balun; VHF `333 mm` arms operate in fundamental $\lambda/4$ mode across 174–216 MHz.

### 4.3 Phase Lines & Crossover Phasing

- Two parallel vertical `3.0 mm` OD 12 AWG THHN wires connect the four bays at a constant **25.0 mm** center-to-center spacing (`X = ±12.5 mm`).
- **Crossover Transposition:** Phase lines cross over (`180°` phase inversion) at mid-span between Bay 1–2 and between Bay 3–4 so all four bays add in broadside electrical phase.
- **Crossover Spacing:** Phase Crossover Spacers maintain **≥5.0 mm** solid plastic/air dielectric separation between crossing THHN wires.
- **Center Feed:** The array is fed at the exact physical midpoint (`Z = 37.5 mm` of the `75.0 mm` active Center Feed Hub) between Bay 2 and Bay 3, ensuring zero vertical beam squint.

### 4.4 Free-Hanging Balun & Coaxial Strain Relief

- **Model:** Commercial **RCA Outdoor Matching Transformer VH101R** (`300:75 Ω`, 4:1 ratio; tapered cone housing measuring **`20.5 mm` max diameter**, fork lugs compatible with `M4` screws).
- **Free-Hanging Mounting Architecture:** Instead of an enclosed housing recess, the transformer's two fork/spade lugs clamp directly onto the two `M4 × 20 mm` terminal posts (`X = ±9.5 mm, Z = 37.5 mm`) on the front of the Center Feed Hub, allowing the `20.5 mm` cone body and downward F-connector to hang naturally in front of the spine (`~120+ mm` above the `500 mm` window sash lock).
- **Spine Strain Relief:** Integrated **5.0 × 2.2 mm zip-tie slots** on the lower Center Feed Hub and on the Bay Brackets allow the builder to anchor the 75 Ω RG6 coaxial cable directly to the rigid spine (with a small slack loop into the balun F-connector), isolating 100% of cable weight from the balun's twin-lead wires.

---

## 5. Center Feed Hub Generator (`bt4v_center_feed.py`)

### 5.1 Purpose & Output

Generates the slimmed central structural and electrical feed hub located directly between Bay 2 and Bay 3, exported as **`stl/BT4V_Center_Feed.stl`**. Quantity required: **1**.

### 5.2 Geometry & Features

| Feature | Requirement |
|---|---|
| Body Dimensions | **40.0 mm (X) × 18.0 mm (Y) × 85.0 mm (Z)** (`75.0 mm` active body + `10.0 mm` tenon, yielding `105.0 mm` Bay 2–3 center-to-center pitch; slimmed to `18.0 mm` Y depth with **no recessed balun housing pocket**) |
| Feed Terminal Posts | 2 × **M4** clearance through-holes (**Ø4.3 mm**) at **`X = ±9.5 mm` (`19.0 mm` pitch), `Z = 37.5 mm`** (exact electrical midpoint) with rear captured hex nut pockets (**7.2 mm across flats × 3.5 mm deep**) for `M4 × 20 mm` screws clamping the RCA VH101R fork lugs and stripped phase lines |
| Wire Channels & Clamping Lands | Continuous **3.2 mm wide × 3.0 mm deep** front vertical wire channels at **`25.0 mm` pitch (`X = ±12.5 mm`)** for `3.0 mm` THHN wire, stepping up to a **1.5 mm deep** clamping saddle across `Z = 32.5..42.5 mm` so stripped `2.05 mm` bare copper clamps tightly under `Ø9.0 mm` `M4` washers |
| Spine Interlock Joints | Standardized male tenon (`+Z`, `12.0 × 8.0 × 10.0 mm`, `Z: 75.0..85.0`) with **Ø3.3 mm** `M3` cross-bolt hole at `Z = 80.0 mm`, and female mortise (`-Z`, `12.0 × 8.0 × 10.0 mm`, `Z: 0.0..10.0`) with **Ø3.3 mm** `M3` through-hole and rear captured **M3 hex nut pocket (`5.7 mm across flats × 2.8 mm deep`)** at `Z = 5.0 mm` |
| Coax Strain Relief | Integrated **5.0 × 2.2 mm** zip-tie pass-through slot in the lower spine web (`Z ≈ 14–18 mm`, above the bottom mortise) for anchoring the free-hanging balun's RG6 coax lead |
| Profile Shaping | Flanged I-beam lightening pockets and `30.0 mm` upper/lower spine transition shoulders maintaining full `18.0 mm` Y depth around the bottom mortise and central `M4` bosses |

### 5.3 Diagnostic & Validation Requirements

- Print bounding box, volume, solid count, and validity.
- Output must be **one valid solid** (`Valid: True`) with bounding box **40.0 × 18.0 × 85.0 mm (±0.1 mm)** and volume approximately **24,000 mm³ (±2%)**.

---

## 6. Whisker Bay Bracket Generator (`bt4v_bay_bracket.py`)

### 6.1 Purpose & Output

Generates the whisker mounting bracket used at each of the four bays (Bays 1, 2, 3, and 4), exported as **`stl/BT4V_Bay_Bracket.stl`**. Quantity required: **4**.

### 6.2 Geometry & Features

| Feature | Requirement |
|---|---|
| Body Dimensions | **50.0 mm (X) × 18.0 mm (Y) × 40.0 mm (Z)** (`30.0 mm` active body height + `10.0 mm` tenon) |
| Whisker Flare Guide | Dual angled guide channels (`3.2 mm` wide × `3.0 mm` deep) supporting both **32.5°** (UHF) and **25.5°** (VHF) `3.0 mm` THHN whisker arms centered symmetrically at `Z = 15.0 mm` |
| Offset Apex Clamp Posts | 2 × **M4** through-holes (**Ø4.3 mm**) centered at **`X = ±9.5 mm` (`19.0 mm` pitch), `Z = 15.0 mm`** with rear captured hex nut pockets (**7.2 mm across flats × 3.5 mm deep**) for `M4 × 20 mm` screws; rounded stripped-wire apex wrap seat tangent to `X = ±12.5 mm` phase lines |
| Phase Line Channels & Saddles | Vertical front guide channels (**3.2 × 3.0 mm**) at **`25.0 mm` pitch (`X = ±12.5 mm`)**, stepping up to a **1.5 mm deep** clamping saddle across `Z = 10.0..20.0 mm` so stripped `2.05 mm` bare copper whisker apexes and phase lines clamp directly together under `Ø9.0 mm` `M4` washers |
| Spine Interlock (`M3`) | Male tenon (`+Z`, `12.0 × 8.0 × 10.0 mm`, **Ø3.3 mm** hole at `Z = 35.0 mm`) and female mortise (`-Z`, `12.0 × 8.0 × 10.0 mm`, **Ø3.3 mm** hole + rear **5.7 mm AF × 2.8 mm deep** captured `M3` hex nut pocket at `Z = 5.0 mm`) |
| Backing Strut Sockets | 4 × lateral wing mortise sockets (**4.2 × 6.2 × 4.2 mm** at upper and lower whisker exit stations) to lock the root tenons of `bt4v_bowtie_backing.py` |
| Coax Strain-Relief Slot | Integrated **5.0 × 2.2 mm** zip-tie pass-through slot in the central spine web (`X = 0, Z ≈ 23.0 mm`, clear of mortise and `M4` bosses) allowing RG6 coax anchoring on lower bays (Bays 3 & 4) |

### 6.3 Diagnostic & Validation Requirements

- Bounding box extents: **50.0 × 18.0 × 40.0 mm (±0.1 mm)**.
- Single valid solid, volume approximately **19,000 mm³ (±2%)**.

---

## 7. Spine Segment Generator (`bt4v_spine_segment.py`)

### 7.1 Purpose & Output

Generates the modular vertical spine strut that spaces outer adjacent bay brackets at the exact **105.0 mm** pitch, exported as **`stl/BT4V_Spine_Segment.stl`**. Quantity required: **2** (between Bay 1–2 and Bay 3–4).

### 7.2 Geometry & Features

| Feature | Requirement |
|---|---|
| Dimensions | **30.0 mm (X) × 14.0 mm (Y) × 85.0 mm (Z)** (`75.0 mm` active body length + `10.0 mm` tenon, yielding `15.0 + 75.0 + 15.0 = 105.0 mm` bay center-to-center pitch) |
| Cross Section | `30.0 mm (X) × 14.0 mm (Y)` rigid flanged I-beam profile narrowing to a **20.0 mm wide × 30.0 mm tall** mid-span waist (`Z = 22.5..52.5 mm`) for Phase Crossover Spacer clip mounting |
| Phase Line Grooves | 2 × parallel **3.2 × 3.0 mm** wire grooves spaced **25.0 mm** apart (`X = ±12.5 mm`) on front face for straight-through `3.0 mm` THHN routing |
| Joint Ends (`M3`) | Male tenon (`+Z`, `12.0 × 8.0 × 10.0 mm`, **Ø3.3 mm** hole at `Z = 80.0 mm`) and female mortise (`-Z`, `12.0 × 8.0 × 10.0 mm`, **Ø3.3 mm** hole + rear **5.7 mm AF × 2.2 mm deep** captured `M3` hex nut pocket at `Z = 5.0 mm`, preserving solid wall backing to the `8.0 mm` mortise) |
| Bed Fit | Fits flat on any `180 × 180 mm`, `220 × 220 mm`, or `235 × 235 mm` build plate |

### 7.3 Diagnostic & Validation Requirements

- Bounding box extents: **30.0 × 14.0 × 85.0 mm (±0.1 mm)**.
- Single valid solid, volume approximately **15,500 mm³ (±2%)**.

---

## 8. Phase Crossover Spacer Generator (`bt4v_phase_crossover.py`)

### 8.1 Purpose & Output

Generates the clip-on phase transposition spacer placed at mid-span on Spine Segments 1 and 2 (between Bay 1–2 and Bay 3–4), exported as **`stl/BT4V_Phase_Crossover.stl`**. Quantity required: **2**.

### 8.2 Geometry & Features

| Feature | Requirement |
|---|---|
| Dimensions | **35.0 mm (X) × 12.0 mm (Y) × 30.0 mm (Z)** |
| Crossing Channels | Two diagonal crossing **3.2 mm wide × 3.0 mm deep** wire channels on separate front and rear planes entering/exiting at **25.0 mm** pitch (`X = ±12.5 mm`) for `3.0 mm` THHN phase lines |
| Dielectric Separation | Minimum **5.0 mm** solid plastic/air dielectric bridge (`6.0 mm` nominal) between crossing wire channels |
| Spine Retention | Rear `20.0 mm` seating recess and snap-fit retention clip to lock securely onto the `20.0 × 30.0 mm` mid-span waist of `bt4v_spine_segment.py` |

### 8.3 Diagnostic & Validation Requirements

- Bounding box extents: **35.0 × 12.0 × 30.0 mm (±0.1 mm)**.
- Single valid solid, volume approximately **6,100 mm³ (±2%)**.

---

## 9. Full-Length Bowtie Backing Strut Generator (`bt4v_bowtie_backing.py`)

### 9.1 Purpose & Output

Generates the universal interlocking snap-fit backing strut running behind every insulated V-whisker arm from bay bracket wing root to wire tip, exported as **`stl/BT4V_Bowtie_Backing.stl`**. Quantity required: **24** (1 strut per `175 mm` UHF arm across Bays 2 & 3 [8 pcs]; 2 daisy-chained struts per `333 mm` VHF arm across Bays 1 & 4 [16 pcs]).

### 9.2 Geometry & Features

| Feature | Requirement |
|---|---|
| Purpose & Window Fit | Permanently locks exact flare angles (`32.5°` UHF, `25.5°` VHF) across all 16 arms while sizing 2 daisy-chained VHF struts to **674.2 mm** true overall array width (`< 700 mm` window envelope) |
| Dimensions & Span | **164.0 mm (X) × 12.0 mm (Y) × 8.0 mm (Z)** (`160.0 mm` active body span + `4.0 mm` root tenon; fits `180×180`, `220×220`, and `235×235 mm` beds flat) |
| Calibrated THHN C-Clip | Continuous C-clip snap-fit wire retention channel along top face featuring a **2.45 mm snap throat** opening into a **Ø3.15 mm circular wire cavity**, gripping `3.0 mm` OD insulated 12 AWG THHN wire with zero rattle |
| Interlock Ends | Male root tenon at `-X` (`4.0 × 6.0 × 4.0 mm`) mating with Bay Bracket wing sockets, and female tip mortise socket at `+X` (`4.2 × 6.2 × 4.2 mm`) allowing a second strut to daisy-chain flush for `333 mm` VHF arms |
| Strut Profile | Ribbed I-beam truss profile (`12.0 mm` wide × `8.0 mm` high) with central web lightening windows (~`2.5 g` each) |

### 9.3 Diagnostic & Validation Requirements

- Bounding box extents: **164.0 × 12.0 × 8.0 mm (±0.1 mm)**.
- Single valid solid, volume approximately **2,000 mm³ (±2%)**.

---

## 10. Top Hanging Cap Generator (`bt4v_hanging_cap.py`)

### 10.1 Purpose & Output

Generates the top termination cap locking onto the top tenon of Bay 1, exported as **`stl/BT4V_Hanging_Cap.stl`**. Quantity required: **1**.

### 10.2 Geometry & Features

| Feature | Requirement |
|---|---|
| Dimensions | **44.0 mm (X) × 18.0 mm (Y) × 30.0 mm (Z)** |
| Spine Mortise (`M3`) | Bottom female mortise socket (`12.0 × 8.0 × 10.0 mm`) with **Ø3.3 mm** `M3` cross-bolt hole and rear captured **M3 hex nut pocket (`5.7 mm AF × 2.8 mm deep`)** at `Z = 5.0 mm` mating to Bay 1 top tenon |
| Suspension Points | 2 × **Ø5.0 mm** eyelets spaced **30.0 mm** apart along the X axis (`X = ±15.0 mm, Z = 23.0 mm`), tucked `32.5 mm` below Bay 1's upper VHF whisker tips so window hooks add zero extra vertical height |
| Anti-Rotation | Dual-point suspension prevents antenna twisting when hung against an upper window pane |

### 10.3 Diagnostic & Validation Requirements

- Bounding box extents: **44.0 × 18.0 × 30.0 mm (±0.1 mm)**.
- Single valid solid, volume approximately **7,400 mm³ (±2%)**.

---

## 11. Fit Coupon Generator (`bt4v_fit_coupon.py`)

### 11.1 Purpose & Output

Generates a pre-print calibration and fit-test coupon, exported as **`stl/BT4V_Fit_Coupon.stl`**. Printed first to verify printer dimensional accuracy against `3.0 mm` THHN wire and `M4` / `M3` hardware before printing the 34 production parts.

### 11.2 Required Features

The coupon measures **90.0 × 50.0 × 10.0 mm** and tests:
1. **THHN friction channels:** **2.9, 3.0, 3.1, 3.2 mm** widths (`× 3.0 mm` deep) for calibrating `3.0 mm` OD insulated 12 AWG THHN wire fit.
2. **THHN C-clip snap channels:** **2.35, 2.45, 2.55 mm** C-clip snap mouths over a **Ø3.15 mm** round cavity (matching `bt4v_bowtie_backing.py`).
3. **M4 clamping hardware stack:** **Ø4.3 mm** clearance hole with **7.2 mm across-flats × 3.5 mm deep** captured `M4` hex nut pocket alongside a stepped `1.5 mm` bare-copper clamping saddle.
4. **Spine interlock joint (`M3`):** Male tenon (`12.0 × 8.0 × 10.0 mm`) and female mortise (`12.0 × 8.0 × 10.0 mm`) sample with **Ø3.3 mm** `M3` cross-bolt holes and a **5.7 mm across-flats × 2.8 mm deep** captured `M3` hex nut pocket.
5. **Center-feed lug & phase pitch station:** **19.0 mm** pitch `M4` terminal test posts alongside **25.0 mm** pitch phase-line grooves for verifying RCA VH101R fork lug seating and `M4` washer coverage.
6. **Backing strut root socket:** Full-depth **4.2 × 6.2 × 4.2 mm** mortise socket on the full-height top deck for testing `bt4v_bowtie_backing.py` root tenon fit.

### 11.3 Diagnostic & Validation Requirements

- Bounding box extents: **90.0 × 50.0 × 10.0 mm (±0.1 mm)**.
- Single valid solid, volume approximately **26,500 mm³ (±2%)**.

---

## 12. Drawing & Preview Generators

### 12.1 2D Technical Drawing (`bt4v_drawing.py`)

Generates **`BT4-V 2D Drawing.png`** (2200 × 1500 px) using Pillow:
- Title block: `"BT4-V 3D PRINTED ANTENNA — 4-BAY BOWTIE + VHF (v0.4.0)"`.
- Front elevation showing all 4 bays at **105.0 mm** pitch (`315.0 mm` active array span, **470.0 mm** overall height inside a `700 × 500 mm` top window pane), true whisker spans (**361.0 mm** UHF, **674.2 mm** VHF), straight `25.0 mm` THHN phase lines with `X = ±9.5 mm` offset `M4` clamping posts, crossovers, and 24 interlocking `164.0 mm` backing struts.
- Side profile view showing the slim `18.0 mm` Center Feed Hub, **free-hanging `20.5 mm` cone-shaped RCA VH101R balun** on the front (`+Y`) side with lower-spine zip-tie RG6 coax strain relief, `M3` captured-nut spine joints (7 active joints), and top hanging eyelets.
- Updated RF channel table (Channels 7–36), 34-part printed BOM (`~205 g`), `M4`/`M3` hardware table, and THHN window-stripping assembly notes.
- Must validate CLI arguments and exit with code `2` on unrecognized flags.

### 12.2 3D Parts Preview (`bt4v_preview.py`)

Generates **`BT4-V Parts Preview.png`** (1800 × 800 px) using Pillow:
- Multi-panel visual rendering of all 7 generated `v0.4.0` STL models (`BT4V_Center_Feed`, `BT4V_Bay_Bracket`, `BT4V_Spine_Segment`, `BT4V_Phase_Crossover`, `BT4V_Bowtie_Backing`, `BT4V_Hanging_Cap`, and `BT4V_Fit_Coupon`) plus the 8-piece / **7-joint** Modular Spine Assembly card with updated `v0.4.0` dimensions and `M4`/`M3` callouts.
- Must validate CLI arguments and exit with code `2` on unrecognized flags.

---

## 13. Build Orchestration (`bt4v_generate_all.sh`)

### 13.1 Purpose & Behavior

A single headless bash script that generates every STL and PNG artifact from clean source:
- Sets `set -euo pipefail`.
- Uses `FREECAD_CMD` (defaults to `freecadcmd` or `/snap/bin/freecad.cmd`).
- `mkdir -p stl` prior to export.
- Executes all 9 Python generators in sequence:
  1. `python/bt4v_center_feed.py`
  2. `python/bt4v_bay_bracket.py`
  3. `python/bt4v_spine_segment.py`
  4. `python/bt4v_phase_crossover.py`
  5. `python/bt4v_hanging_cap.py`
  6. `python/bt4v_fit_coupon.py`
  7. `python/bt4v_bowtie_backing.py`
  8. `python/bt4v_drawing.py`
  9. `python/bt4v_preview.py`
- Verifies that all 7 STLs exist and are non-empty in `stl/` and both PNGs exist in root.
- Exits with status `0` on complete success, or non-zero on any failure.

---

## 14. Assembly, Wiring & Installation (`ASSEMBLY.md`)

### 14.1 Whisker Cutting, Window-Stripping & Backing Strut Assembly

1. **Cut lengths (`3.0 mm` OD 12 AWG THHN — keep insulation ON):**
   - **4 × VHF whisker wires:** **676 mm** each (`333 mm` per arm + `10 mm` center apex wrap).
   - **4 × UHF whisker wires:** **360 mm** each (`175 mm` per arm + `10 mm` center apex wrap).
   - **2 × Phase line wires:** **370 mm** each.
2. **Localized Stripping:**
   - Strip a **10–12 mm bare-copper (`2.05 mm`) window** at the midpoint apex of each of the 8 whisker wires, and at the 5 clamping stations along each `370 mm` phase line (`Z = +157.5, +52.5, 0.0, -52.5, -157.5 mm`). Leave THHN insulation intact everywhere else.
3. **Bending & Full-Length Backing Strut Assembly:**
   - Bend each whisker midpoint around an `M4` screw shank: VHF to **25.5°** flare; UHF to **32.5°** flare.
   - Snap **1 × `BT4V_Bowtie_Backing.stl`** (`164.0 mm`) onto each of the 8 insulated UHF arms (`175 mm`).
   - Snap **2 × daisy-chained `BT4V_Bowtie_Backing.stl`** onto each of the 8 insulated VHF arms (`333 mm`), interlocking the outer strut's `4.0 mm` root tenon into the inner strut's `4.2 mm` tip mortise.

### 14.2 Spine Assembly, Wiring & Free-Hanging Balun

1. Assemble the 8-piece central spine from top to bottom: Top Hanging Cap → Bay Bracket 1 → Spine Segment 1 → Bay Bracket 2 → Center Feed Hub → Bay Bracket 3 → Spine Segment 2 → Bay Bracket 4 (`105.0 mm` bay pitch). Lock all **7 joints** using `M3 × 14/16 mm` screws (on the 2 Spine Segment mortises) and `M3 × 20 mm` screws (on the 5 Bracket/Hub/Cap mortises) into the rear captured `M3` hex nuts.
2. Lay the two straight `370 mm` THHN phase lines into the `25.0 mm` pitch front guide grooves, aligning their stripped windows over the `1.5 mm` clamping saddles.
3. Snap the two **Phase Crossover Spacers** onto the `20.0 mm` mid-span waists of Spine Segments 1 and 2, crossing the insulated phase lines with `≥5.0 mm` dielectric separation.
4. Plug the backing-strut root tenons into the 4 lateral wing sockets on each Bay Bracket, wrap the stripped whisker apexes onto the clamping saddles alongside the stripped phase lines, and tighten **8 × `M4 × 20 mm` screws + `M4` flat washers + rear captured `M4` hex nuts**.
5. Slide the **RCA VH101R** (`20.5 mm` cone body) fork lugs under the **2 × `M4 × 20 mm` screws + `M4` washers** on the Center Feed Hub (`Z = midpoint`), clamping the lugs and stripped phase lines together while letting the balun hang freely in front of the spine.
6. Connect the 75 Ω RG6 coaxial cable to the balun's downward F-connector and secure the coax cable to the lower spine (Center Feed / Bay 3 / Bay 4) with nylon zip-ties through the `5.0 × 2.2 mm` strain-relief slots.

### 14.3 Top-Pane Window Installation

- **Top-Pane Suspension:** Hang inside the clear **`700 × 500 mm` (`70 × 50 cm`) upper window pane** from the dual `Ø5.0 mm` Hanging Cap eyelets facing local broadcast towers.
- **Sash Lock & Screen Clearance:** Confirm the entire `674.2 × 470.0 mm` array and free-hanging balun sit completely above the `500 mm` mid-window sash lock and completely clear of the lower-pane insect screen.

---

## 15. Bill of Materials (`BT4-V BOM.md`)

| Item | Description | Qty |
|---|---|---|
| **Printed Parts** | 1 × Center Feed (`40×18×85`), 4 × Bay Brackets (`50×18×40`), 2 × Spine Segments (`30×14×85`), 2 × Crossovers (`35×12×30`), 24 × Bowtie Backing Struts (`164×12×8`), 1 × Hanging Cap (`44×18×30`), + 1 × optional Fit Coupon (`90×50×10`) — PETG/PLA, `198,600 mm³` (`~205 g` production set) | 1 set (34 pcs + coupon) |
| **Wire** | 12 AWG solid copper THHN wire (`3.0 mm` insulated OD, `2.05 mm` bare copper) — **~4.9 metres** total (insulation retained; stripped only at 10 clamps) | 1 roll / cut length |
| **Balun** | RCA Outdoor Matching Transformer VH101R (`300:75 Ω` 4:1, `20.5 mm` max cone OD, `M4`-compatible fork lugs; free-hanging) | 1 |
| **Terminal Hardware** | `M4 × 20 mm` Phillips round/pan-head machine screws, `M4` flat washers (`~9.0 mm` OD), `M4` hex nuts | 10 sets |
| **Spine Joint Hardware** | `2 × M3 × 14 mm` (or `16 mm`) screws + `5 × M3 × 20 mm` screws + `7 × M3` hex nuts (+ optional `M3` washers & 1–2 spares) | 7 active sets (8–9 w/ spares) |
| **Strain Relief & Feed** | Nylon zip-ties (`≤4.8 × 1.8 mm`) + 75 Ω RG6 coaxial cable with male F-connector + window suction-cup hooks / cord (rated ≥1 kg) | 2–3 zip-ties + coax |

---

## 16. Non-Functional Requirements

### 16.1 FDM Printing Constraints

- **Bed Size:** Longest part is `164.0 mm` (`BT4V_Bowtie_Backing.stl`), fitting flat on `180 × 180 mm`, `220 × 220 mm`, and `235 × 235 × 250 mm` print beds without diagonal rotation.
- **Nozzle & Profile:** `0.4 mm` nozzle, `0.2 mm` layer height, `3` perimeters, `30%` gyroid or grid infill.
- **Material:** PETG or ASA recommended for sunny window exposure; PLA supported for calibration coupons and low-sun indoor windows.
- **No Supports Required:** All 7 geometries print flat on the build plate with zero support material.

### 16.2 Software Dependencies

- FreeCAD (`>= 0.20`) with Python 3 API (`Part`, `Mesh` modules).
- Python 3 (`>= 3.8`) with Pillow (`PIL`) for 2D drawing and 3D preview generation.
- DejaVu Sans / DejaVu Sans Bold fonts at `/usr/share/fonts/truetype/dejavu/`.
- POSIX-compliant bash shell.

### 16.3 Exit Codes & Geometry Verification Baseline

- All 9 Python scripts (`7` FreeCAD + `2` Pillow) must return exit code `0` on success, `1` on execution/geometry/export failure, and `2` on invalid/unrecognized CLI flags.
- Canonical `v0.4.0` geometry verification baseline (`±0.1 mm` per-axis bounding box tolerance, `±2%` solid volume tolerance, `Solids == 1`, `Shells == 1`, `isValid() == True`):

| Part | Nominal BBox (X × Y × Z mm) | Nominal Volume (mm³) | Allowed ±2% Volume Range (mm³) | Tolerance |
|---|---|---|---|---|
| `stl/BT4V_Center_Feed.stl` | `40.0 × 18.0 × 85.0` | `24,000` | `23,520 – 24,480` | ±2% |
| `stl/BT4V_Bay_Bracket.stl` | `50.0 × 18.0 × 40.0` | `19,000` | `18,620 – 19,380` | ±2% |
| `stl/BT4V_Spine_Segment.stl` | `30.0 × 14.0 × 85.0` | `15,500` | `15,190 – 15,810` | ±2% |
| `stl/BT4V_Phase_Crossover.stl` | `35.0 × 12.0 × 30.0` | `6,100` | `5,978 – 6,222` | ±2% |
| `stl/BT4V_Bowtie_Backing.stl` | `164.0 × 12.0 × 8.0` | `2,000` | `1,960 – 2,040` | ±2% |
| `stl/BT4V_Hanging_Cap.stl` | `44.0 × 18.0 × 30.0` | `7,400` | `7,252 – 7,548` | ±2% |
| `stl/BT4V_Fit_Coupon.stl` | `90.0 × 50.0 × 10.0` | `26,500` | `25,970 – 27,030` | ±2% |

---

## 17. Out of Scope

- Active powered preamps or motorized rotators.
- VHF-Low (Channels 2–6, 54–88 MHz) elements exceeding indoor window dimensions.
- Heavy metallic reflector screens (design is optimized for lightweight window top-pane hanging).
- Custom winding of RF baluns (commercial RCA VH101R is used directly).
- Outdoor mast mounting hardware beyond lightweight window suspension.

---

## 18. Revision History

| Version | Date | Description |
|---|---|---|
| **0.1.0** | November 2026 | Initial project baseline for **BT4-V 3D Printed Antenna**. |
| **0.2.0** | November 2026 | Added specification for localized **Mid-Span Bowtie Support Struts** (`bt4v_bowtie_support.py`) to assist arm positioning. |
| **0.3.0** | November 2026 | Replaced localized tine spreaders and mid-span supports with universal interlocking **Full-Length Bowtie Backing Struts** (`bt4v_bowtie_backing.py`, 1 per UHF arm, 2 daisy-chained per VHF arm) and unified 130.0 mm bay pitch with straight-through 25.0 mm phase-line grooves. |
| **0.4.0** | November 2026 | Caliper-verified hardware & compact **`700 × 500 mm` (`70 × 50 cm`) top-pane window redesign** for RF Channels 7–36: tightened bay pitch to **105.0 mm** (`75.0 mm` active Center Feed Hub & Spine Segments, `85.0 mm` total Z) and shortened Bowtie Backing Struts to **164.0 mm** (`160.0 mm` active + `4.0 mm` tenon) with **333 mm** VHF / **175 mm** UHF arms (`674.2 × 470.0 mm` true overall envelope clearing mid-window sash locks and lower insect screens); retained **3.0 mm OD 12 AWG THHN insulation** everywhere (`2.45 mm` C-clip snap throat into `Ø3.15 mm` cavity) with localized `10–12 mm` stripped `2.05 mm` bare-copper contact windows on stepped `1.5 mm` clamping saddles; offset `M4` clamping posts to **`X = ±9.5 mm`** tangent to `25.0 mm` phase grooves; slimmed Center Feed Hub to **18.0 mm** depth (`40 × 18 × 85 mm`) for uniform **`10 × M4 × 20 mm`** terminal screws and a **free-hanging `20.5 mm` cone-shaped RCA VH101R balun** with `5.0 × 2.2 mm` lower-spine RG6 zip-tie strain-relief slots; upgraded all 7 modular spine joints from `M2.5` pins to **`M3` bolts (`Ø3.3 mm` holes + rear `5.7 mm` AF captured `M3` hex nut pockets: `2 × M3 × 14/16 mm` + `5 × M3 × 20 mm`)**; and synchronized Fit Coupon test stations, CLI exit-code `2` contracts, and §16.3 volume baselines (`~205 g` production set). |
