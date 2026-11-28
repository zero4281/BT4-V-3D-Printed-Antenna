# BT4-V 3D Printed Antenna — 4-Bay Bowtie + VHF-High

**Version:** 0.4.0  
**Project:** BT4-V 3D Printed Antenna  
**Primary Output:** FreeCAD-generated STL parts, 2D technical drawing, part preview rendering, assembly guide, and bill of materials  

---

## 1. Overview

**BT4-V** is a high-performance, 4-bay bowtie digital television (DTV) antenna with integrated VHF-High coverage (RF Channels 7–36), engineered for 3D-printed fabrication and compact indoor window top-pane suspension.

The antenna combines:
- **Four co-phased bowtie bays** arranged vertically along a 7-joint `M3`-bolted modular 3D-printed spine at an exact **105.0 mm** center-to-center pitch (`315.0 mm` active 4-bay span, `390.0 mm` spine-only height).
- **Compact `70 × 50 cm` (`700 × 500 mm`) Top-Pane Window Envelope:** True overall physical dimensions of **674.2 mm wide × 470.0 mm tall** (`67.4 × 47.0 cm`), hanging strictly inside a `700 × 500 mm` upper window pane completely clear of mid-window sash locks (`30.0 mm` vertical clearance) and lower-pane metallic insect screens (`12.9 mm` lateral clearance per side, with the Top Hanging Cap tucked `32.5 mm` below Bay 1's upper VHF tips so center window hooks add zero extra height).
- **Strictly horizontal polarisation (0° tilt across all elements)**, eliminating cross-polarisation loss.
- **Dual-band coverage (Channels 7–36):** The inner two bays (Bays 2 and 3) are tuned for broadband 300 Ω UHF reception (470–608 MHz, channels 14–36; `175 mm` arms, `361.0 mm` span), while the outer two bays (Bays 1 and 4, top and bottom) feature extended whiskers tuned for VHF-High reception (174–216 MHz, channels 7–13; `333 mm` arms, `674.2 mm` span), calibrated for **`3.0 mm` OD insulated 12 AWG THHN copper wire** (insulation retained everywhere except `10–12 mm` bare-copper contact windows clamped on stepped `1.5 mm` saddles via tangent-offset `X = ±9.5 mm` `M4 × 20 mm` terminals).
- **Full-Length Interlocking Bowtie Backing Struts:** Continuous 3D-printed C-clip snap-fit backing struts (`164.0 mm` overall, `160.0 mm` active span; `2.45 mm` snap throat over `Ø3.15 mm` circular cavity) running behind every insulated V-whisker arm from bay bracket root to wire tip (1 strut per `175 mm` UHF arm; 2 daisy-chained struts per `333 mm` VHF arm), permanently locking exact flare angles (`32.5°` UHF, `25.5°` VHF) and eliminating gravity sag, droop, or vibration while printing flat on **`180 × 180 mm`+** beds.
- **Free-Hanging RCA VH101R Matching Transformer & Spine Strain Relief:** A commercial 300:75 Ω outdoor matching transformer (`20.5 mm` max cone OD, 4:1 balun) attaches via fork/spade lugs directly to the slim `18.0 mm` Center Feed Hub's front `M4 × 20 mm` terminals and hangs freely in front of the spine, while integrated `5.0 × 2.2 mm` lower-spine zip-tie strain-relief slots carry 100% of the 75 Ω RG6 coaxial feedline weight.

BT4-V delivers +6 to +8 dBi forward gain across UHF and +3 to +4 dBi across VHF-High in an ultra-lightweight (`~205 g` printed production mass, `198,600 mm³` across 34 parts), flat, modular form factor. Detailed build instructions and material inventories are provided in `ASSEMBLY.md` and `BT4-V BOM.md`.

---

## 2. Repository Structure

```
BT4-V-Antenna/
├── README.md                     # This document
├── Requirements.md               # Authoritative functional baseline
├── Plan.md                       # Implementation plan and task tracking
├── Testing Strategy.md           # Verification procedures and test baselines
├── Bugs.md                       # Issue tracker
├── ASSEMBLY.md                   # Step-by-step physical assembly & build guide
├── BT4-V BOM.md                  # Bill of materials and hardware stack
├── Update.md                     # Gap assessment and migration tracking
├── bt4v_generate_all.sh          # Headless build orchestrator
│
├── BT4-V 2D Drawing.png          # Generated technical drawing
├── BT4-V Parts Preview.png       # Generated 3D part rendering preview
│
├── python/                       # FreeCAD and Pillow generators
│   ├── bt4v_center_feed.py       # Slim center feed hub with M4 feed terminals
│   ├── bt4v_bay_bracket.py       # Whisker mounting bracket (Bays 1–4)
│   ├── bt4v_spine_segment.py     # Interlocking modular vertical spine struts
│   ├── bt4v_phase_crossover.py   # Phase-line crossover insulator / guide
│   ├── bt4v_bowtie_backing.py    # Full-length interlocking bowtie backing strut
│   ├── bt4v_hanging_cap.py       # Top hanging cap with suspension eyelets
│   ├── bt4v_fit_coupon.py        # Pre-print tolerance and snap-fit coupon
│   ├── bt4v_drawing.py           # 2D technical drawing generator (Pillow)
│   └── bt4v_preview.py           # 3D part preview generator (Pillow)
│
└── stl/                          # Generated 3D printable meshes (git-ignored)
    ├── BT4V_Center_Feed.stl
    ├── BT4V_Bay_Bracket.stl
    ├── BT4V_Spine_Segment.stl
    ├── BT4V_Phase_Crossover.stl
    ├── BT4V_Bowtie_Backing.stl
    ├── BT4V_Hanging_Cap.stl
    └── BT4V_Fit_Coupon.stl
```

`stl/` is git-ignored. Never hand-edit an STL file — modify the Python generators and regenerate.

---

## 3. Requirements & Dependencies

| Dependency | Minimum Version | Notes |
|---|---|---|
| **FreeCAD** | `>= 0.20` (Tested on 1.1.4) | Headless parametric 3D solid modelling (`Part`, `Mesh`) |
| **Python** | `>= 3.8` (Tested on 3.12) | Generator logic and math |
| **Pillow (`PIL`)** | `>= 9.0` (Tested on 10.2.0) | 2D technical drawing and 3D preview rendering |
| **System Fonts** | `DejaVu Sans` / `DejaVu Sans Bold` | Text rendering on deliverables |
| **POSIX Bash** | `>= 5.0` | Build orchestration (`bt4v_generate_all.sh`) |
| **3D Printer** | $\ge 180 \times 180 \text{ mm}$ (`180×180`, `220×220`, or `235×235×250 mm`) | Zero-support flat printing; PETG/ASA recommended for sunny windows (PLA supported) |

---

## 4. Build Orchestration

To regenerate all 7 STL models and 2 PNG drawings from clean source:

```bash
FREECAD_CMD=/snap/bin/freecad.cmd ./bt4v_generate_all.sh
```

On native Linux FreeCAD builds providing `freecadcmd`:
```bash
FREECAD_CMD=freecadcmd ./bt4v_generate_all.sh
```

---

## 5. Documentation

- `Requirements.md`: Authoritative `v0.4.0` engineering specification.
- `Plan.md`: Implementation status and task tracking.
- `Testing Strategy.md`: Verification procedures and build regression criteria.
- `ASSEMBLY.md`: Step-by-step physical assembly, THHN window-stripping, and top-pane installation guide.
- `BT4-V BOM.md`: Complete `34`-part (`~205 g`) bill of materials, `M4`/`M3` fasteners, and print settings.
- `Update.md`: Gap assessment and migration tracking.

---

## 6. License & Proprietary Notice

**Proprietary — all rights reserved.** Copyright © 2026 zero4281. All rights reserved.
