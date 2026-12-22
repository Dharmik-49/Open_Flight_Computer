# Board Constraints (Phase 2)

**File:** `cad/output/board_constraints.json`  
**Generated from:** `cad/rocket_params.py`, `cad/fc_holder.py`, `cad/airframe.py`  
**Purpose:** Single source of truth for PCB envelope, FCM annulus, and FC holder geometry.  
**Read by:** KiCad outline generator, PlatformIO firmware, Phase 3/4/5/6 downstream tools.

---

## FC Outline (Max Envelope)

| Parameter | Value | Notes |
|---|---|---|
| Max Length | 245.0 mm | FC board + LiPo + retention |
| Max Width | 95.0 mm | Board + standoff margins |
| Keep-out (gas-free bulkhead) | min 5.0 mm from edge | Around pyro terminals & GPS window |
| Keep-out (sled standoffs) | min 3.0 mm from edge | Minimum distance to board edges |

### GPS Window

- Diameter: 20.0 mm
- Position: +30.0 mm forward from FC board center, centered on width
- Purpose: Circular window for GPS patch antenna

### Baro Static Ports

- Count: 2
- Diameter: 3.0 mm each
- Positions:
  - Port 1: x = -7.5 mm, y = +12.0 mm (left-forward)
  - Port 2: x = +7.5 mm, y = +12.0 mm (right-forward)
- Purpose: Static pressure measurement for apogee detection

---

## FCM Annulus (Fin Control Module)

| Parameter | Value | Notes |
|---|---|---|
| Outer Diameter | 74.8 mm | FCM OD: fits inside tube ID 75.0 mm (clearance 0.2 mm) |
| Inner Diameter | 28.2 mm | FCM ID: clears motor mount OD 28.0 mm (clearance 0.2 mm) |
| Annulus Area | 3769.8 mm² | Total ring cross-section (= π × (74.8² - 28.2²) / 4) |
| Servo Mount PCD | 70.0 mm | 4 holes for servo mounting |
| Servo Hole Diameter | 3.5 mm | M3 or #4 screw clearance |
| Standoff Mount PCD | 68.0 mm | 4 holes for centering ring retention |
| Standoff Hole Diameter | 3.0 mm | M3 screw |
| Pushrod Exit Angle | 20.0° | Relative to fin plane |

---

## FC Holder (Avionics Sled)

| Parameter | Value | Notes |
|---|---|---|
| Overall Length | 245.0 mm | Board + LiPo + 10 mm margins each end |
| Overall Width | 95.0 mm | Board + 5 mm each side |
| Overall Height | 110.0 mm | max(board, LiPo) + retention foam |
| Board Envelope | 140 × 60 × 25 mm | ESP32 DevKit + breakouts |
| LiPo Envelope | 95 × 35 × 25 mm | 2S LiPo pack |
| Retention Foam Pocket | 5.0 mm | Depth above LiPo |
| Strap Count | 2 | Elastic straps around sled |

### Switch Mounts

| Switch | Diameter | X Position | Y Position |
|---|---|---|---|
| Logic-ARM | 16.0 mm | +80.0 mm (forward) | 0.0 mm |
| Pyro-ARM | 16.0 mm | -80.0 mm (aft) | 0.0 mm |

### Pyro Terminal Pass-Throughs (Forward Bulkhead)

| Parameter | Value |
|---|---|
| Terminal Diameter | 2.5 mm (wire + insulation) |
| Spacing (center-to-center) | 6.0 mm |
| Row Count | 2 rows |
| Row 1 Position: x = -8.0 mm (aft) |
| Row 2 Position: x = +8.0 mm (forward) |
| Y Position: 0.0 mm (centered) |

### Standoff Positions (4 corners, mounting to centering rings)

| Position | X (mm) | Y (mm) |
|---|---|---|
| Aft-Left | -70.0 | -42.5 |
| Aft-Right | +70.0 | -42.5 |
| Forward-Left | -70.0 | +42.5 |
| Forward-Right | +70.0 | +42.5 |

---

## Airframe Geometry (for context)

| Parameter | Value |
|---|---|
| Tube ID | 75.0 mm |
| Tube OD | 79.0 mm |
| Tube Length | 600.0 mm |
| Motor Mount ID | 24.0 mm |
| Motor Mount OD | 28.0 mm |
| Motor Mount Length | 120.0 mm |
| Centering Ring ID | 28.2 mm |
| Centering Ring OD | 74.8 mm |
| Centering Ring Thickness | 3.0 mm |
| Rail Button Diameter | 12.0 mm |
| Rail Button Protrusion | 8.0 mm |
| Rail Button Tail X | -292.0 mm |
| Rail Button Nose X | +292.0 mm |
| Nose Cone Type | ogive |
| Nose Cone Length | 120.0 mm |
| Nose Cone Base Radius | 39.5 mm |
| Nose Cone Shoulder Radius | 66.5 mm |
| Shock Cord Diameter | 6.0 mm |
| Shock Cord Anchor Hole Diameter | 9.0 mm |
| Shock Cord Anchor Radius | 36.5 mm |
| Recovery Bay Length | 80.0 mm |
| Recovery Bay Diameter | 75.0 mm |

---

## Derived Values (do not edit directly)

- FCM Annulus Area: π × (90² - 26²) / 4 = 5093.6 mm²
- Nose Cone Lateral Area: π × 73.5 × 120 = 27,646.2 mm²
- FC Holder Inner Clear Diameter: max(77 mm, 95 + 10) = 105.0 mm (must clear centering ring ID 77 mm and LiPo + margins)

---

**Generated:** Phase 2 mechanical CAD  
**Version:** 0.2 (provisional — mark everything provisional until hardware verification)  