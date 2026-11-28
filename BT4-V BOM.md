# BT4-V 3D Printed Antenna — Bill of Materials (BOM)

**Version:** 0.4.0  
**Project:** BT4-V 3D Printed Antenna  
**Primary Output:** Complete 3D-printed parts inventory, `3.0 mm` THHN wire schedule, metric `M4`/`M3` fasteners, and commercial RF hardware stack  

---

## 1. 3D Printed Parts Inventory

All 3D-printed parts are engineered for flat, zero-support FDM fabrication on **`180 × 180 mm`**, `220 × 220 mm`, or `235 × 235 × 250 mm` build plates (longest part is `164.0 mm`). Total production CAD solid volume is **`198,600 mm³`** with a sliced production mass of approximately **`205 grams`** across **34 production parts** (`+ 1` optional Fit Calibration Coupon).

| Item | Part Name | STL File | Qty | Extents (X × Y × Z mm) | Unit Volume | Set Volume | Sliced Mass (`30%` Infill) | Material & Slicing Notes |
|---|---|---|---|---|---|---|---|---|
| **1** | Center Feed Hub | `BT4V_Center_Feed.stl` | **1** | `40.0 × 18.0 × 85.0` | `24,000 mm³` | `24,000 mm³` | `~25 g` | Slim `18 mm` hub (no balun pocket); flat on `-Y` |
| **2** | Whisker Bay Bracket | `BT4V_Bay_Bracket.stl` | **4** | `50.0 × 18.0 × 40.0` | `19,000 mm³` | `76,000 mm³` | `~19.5 g` ea (`~78 g`) | Bays 1–4 (`105.0 mm` pitch); flat on `-Y` |
| **3** | Spine Segment | `BT4V_Spine_Segment.stl` | **2** | `30.0 × 14.0 × 85.0` | `15,500 mm³` | `31,000 mm³` | `~16 g` ea (`~32 g`) | `75.0 mm` active span + `10 mm` tenon; flat on `-Y` |
| **4** | Phase Crossover Spacer | `BT4V_Phase_Crossover.stl` | **2** | `35.0 × 12.0 × 30.0` | `6,100 mm³` | `12,200 mm³` | `~6.3 g` ea (`~12.5 g`) | Snaps onto `20 × 30 mm` Spine Segment waists |
| **5** | Full-Length Bowtie Backing Strut | `BT4V_Bowtie_Backing.stl` | **24** | `164.0 × 12.0 × 8.0` | `2,000 mm³` | `48,000 mm³` | `~2.1–2.5 g` ea (`~50 g`) | 1/arm UHF (`8` pcs) + 2/arm VHF (`16` pcs); fits `180+` bed |
| **6** | Top Hanging Cap | `BT4V_Hanging_Cap.stl` | **1** | `44.0 × 18.0 × 30.0` | `7,400 mm³` | `7,400 mm³` | `~7.5 g` | Dual `Ø5.0 mm` eyelets (`32.5 mm` below VHF tips) |
| **Total** | **Complete Production Set** | — | **34 parts** | **`674.2 × 470.0 mm` Assembled** | — | **`198,600 mm³`** | **`~205 g`** | **PETG/ASA (sunny window) or PLA (shaded indoor)** |
| **7** | Fit Calibration Coupon *(Optional)* | `BT4V_Fit_Coupon.stl` | **1** | `90.0 × 50.0 × 10.0` | `26,500 mm³` | *(Bench test)* | `~27 g` | Print first to verify all 6 `v0.4.0` fit stations |

---

## 2. Raw Conductors & Wire Stack (`3.0 mm` OD 12 AWG THHN)

Keep the **`3.0 mm` OD PVC/nylon THHN insulation intact** along all whisker arms, inside all 24 C-clip backing struts, and through both Phase Crossover Spacers; strip **only** localized **`10–12 mm` bare-copper (`2.05 mm`) contact windows** at the 8 whisker apexes and 10 phase-line clamping stations.

| Item | Description | Wire Specification | Cut Qty & Length | Total Length | Stripping & Forming Notes |
|---|---|---|---|---|---|
| **1** | **VHF-High Whiskers** (Bays 1 & 4) | 12 AWG solid copper THHN (`3.0 mm` OD, `2.05 mm` bare Cu) | `4 × 676 mm` | `2.70 m` | Strip `10–12 mm` center apex window; bend to `25.5°` flare (`333 mm` arms, `147 mm` tine spread, `674.2 mm` span) |
| **2** | **UHF Whiskers** (Bays 2 & 3) | 12 AWG solid copper THHN (`3.0 mm` OD, `2.05 mm` bare Cu) | `4 × 360 mm` | `1.44 m` | Strip `10–12 mm` center apex window; bend to `32.5°` flare (`175 mm` arms, `98 mm` tine spread, `361.0 mm` span) |
| **3** | **Spine Phase Lines** | 12 AWG solid copper THHN (`3.0 mm` OD, `2.05 mm` bare Cu) | `2 × 370 mm` | `0.74 m` | Dry-fit through crossovers & strip `5 × 10–12 mm` saddle windows per wire (`Z = +157.5, +52.5, 0.0, -52.5, -157.5 mm`) |
| **Total Wire** | **12 AWG Solid Copper THHN/THWN** | **Caliper-verified `3.0 mm` insulated OD** | **10 cut pieces** | **`~4.9 metres`** | Standard building wire; keep insulation ON everywhere outside the 10 clamping windows |

---

## 3. Fasteners, Spine Hardware & Strain Relief

All threaded fasteners use standard metric **Phillips round/pan-head** screws so a single Phillips screwdriver assembles both the electrical clamping terminals and modular spine joints.

| Item | Description | Specification / Dimensions | Active Qty (w/ Spares) | Purpose & Mounting Location |
|---|---|---|---|---|
| **1** | **Terminal Clamping Screws** | `M4 × 20 mm` Phillips round/pan-head machine screws (stainless or zinc steel) | **10 pcs** *(11–12 w/ spares)* | Tangent-offset (`X = ±9.5 mm`, `19.0 mm` pitch) clamping across uniform `18.0 mm` depth on Bay Brackets (`8`) & Center Feed Hub (`2`) |
| **2** | **Terminal Flat Washers** | `M4` flat washers (`~9.0 mm` OD, stainless or zinc steel) | **10 pcs** *(11–12 w/ spares)* | Bridges stripped `2.05 mm` phase wire (`X = ±12.5 mm`) and tangent whisker apex / balun fork lug on `1.5 mm` saddles |
| **3** | **Terminal Hex Nuts** | `M4` standard hex nuts (fits `7.2 mm AF × 3.5 mm` pocket) | **10 pcs** *(11–12 w/ spares)* | Captured in rear (`-Y`) anti-rotation hex pockets on Bay Brackets (`8`) & Center Feed Hub (`2`) |
| **4** | **Spine Segment Joint Screws** | `M3 × 14 mm` (or `M3 × 16 mm`) Phillips round/pan-head machine screws | **2 pcs** *(3 w/ spare)* | Locks the 2 `14.0 mm`-deep Spine Segment mortise joints (`Ø3.3 mm` hole, `2.2 mm` deep rear nut pocket) |
| **5** | **Bracket / Hub / Cap Joint Screws** | `M3 × 20 mm` Phillips round/pan-head machine screws | **5 pcs** *(6 w/ spare)* | Locks the 5 `18.0 mm`-deep mortise joints on Top Hanging Cap (`1`), Bay Brackets 1–3 (`3`), and Center Feed Hub (`1`) (`2.8 mm` pocket) |
| **6** | **Spine Joint Hex Nuts** | `M3` standard hex nuts (fits `5.7 mm AF` pocket) | **7 pcs** *(8–9 w/ spares)* | Captured in rear (`-Y`) anti-rotation hex pockets across all 7 active modular spine joints |
| **7** | **Spine Flat Washers** *(Optional)* | `M3` flat washers (`~7.0 mm` OD) | **7 pcs** *(8–9 w/ spares)* | Optional front-face bearing washers under `M3` pan-head screws |
| **8** | **Coax Strain-Relief Zip-Ties** | Nylon cable zip-ties (`≤4.8 mm` wide × `≤1.8 mm` thick, `~100 mm` long) | **2–3 pcs** | Anchors 75 Ω RG6 coaxial feedline to lower spine via integrated `5.0 × 2.2 mm` slots (Center Feed Hub & Bays 3–4) |

---

## 4. Commercial RF & Window Installation Components

| Item | Component Description | Model / Specification | Qty | Function & `v0.4.0` Integration |
|---|---|---|---|---|
| **1** | **Matching Transformer (Balun)** | Commercial **RCA Outdoor Matching Transformer (`VH101R`)** | **1** | `300:75 Ω` (4:1 ratio), `20.5 mm` max tapered cone OD. Fork/spade lugs clamp onto front `M4 × 20 mm` Center Feed posts; cone hangs freely on `+Y` (`~120+ mm` above `500 mm` sash lock). |
| **2** | **Coaxial Feedline** | **75 Ω RG6 Coaxial Cable** with male F-connectors | As required | Connects downward F-connector on free-hanging RCA VH101R (via slack loop + lower-spine zip-tie strain relief) to TV / ATSC tuner. |
| **3** | **Top-Pane Window Suspension** | Window suction-cup hooks, nylon monofilament, or picture cord (**rated `≥1 kg`**) | **1 set** *(dual-point)* | Suspends the `674.2 × 470.0 mm` array from dual `Ø5.0 mm` Top Hanging Cap eyelets inside a `700 × 500 mm` (`70 × 50 cm`) upper window pane. |

---

## 5. Recommended 3D Printing Profile Summary

- **Compatible Print Beds:** **`180 × 180 mm`**, `220 × 220 mm`, or `235 × 235 × 250 mm` (all 7 STL models fit flat without diagonal rotation).
- **Filament Material:** **PETG or ASA** recommended for sunlit windows (UV and thermal-creep resistance under `M4`/`M3` clamping); **PLA** supported for the calibration coupon and shaded indoor windows.
- **Nozzle Diameter:** `0.4 mm`
- **Layer Height:** `0.2 mm`
- **Wall / Perimeter Count:** `3` perimeters (`≥1.2 mm` shell for stiff `2.45 mm` C-clip snap jaws and `M3`/`M4` bosses)
- **Top / Bottom Solid Layers:** `4` top / `4` bottom layers
- **Infill:** `30%` Gyroid or Grid
- **Support Material:** **None (`0` supports required)** — every geometry prints flat on the build plate.
- **Bed Adhesion:** Skirt (or narrow outer brim on `164.0 mm` backing struts if needed).
