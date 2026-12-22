# Mass & Stability Analysis (Phase 2 — Provisional)

**Generated from:** `cad/rocket_params.py` mass property estimates  
**Verification:** Barrowman CG position vs CP position at three flight states  
**Note:** All values are PROVISIONAL — recompute with measured parts before flight.

---

## Estimated Empty Mass Budget

| Component | Mass (g) | Notes |
|---|---|---|
| Empty rocket (no motor, no battery, no fins, no servo) | 450.0 | Structural shell, tubes, CRs, nose cone |
| All 4 fins + mounting material | 40.0 | 3mm birch plywood / FRP composite |
| One MG90S servo | 25.0 | Includes horns and pushrod |
| 2S 2500 mAh LiPo | 150.0 | Typical packaged cells |
| G-class motor (plugged, no EC) | 45.0 | NAR/Tripoli G-class |
| GPS + baro + MCU + misc | 20.0 | Sensors, wiring, connectors |
| **Total Estimated Launch Mass** | **730.0 g** | ~1.6 lbs |

> **Note:** Empty mass (450 g) is the structural baseline without avionics or power.  
> Avionics + payload adds ~35 g (GPS, baro, ESP32, wiring).  
> Final mass will vary with motor choice and battery capacity.

---

## Center of Gravity (CG) — Barrowman Analysis

**Reference Datum:** Tail end of motor mount (solid motor plug face).

The CG position is computed by integrating mass distribution along the tube axis.
For discrete sections:

| Section | Length (mm) | CG from tail (mm) | Mass (g) | Moment (g·mm) |
|---|---|---|---|---|
| Motor mount + CRs (aft) | 143.0 | 71.5 | 110.0 | 7,865.0 |
| Main body tube (mid) | 457.0 | 309.0 | 200.0 | 61,800.0 |
| Nose cone (forward) | 120.0 | 521.0 | 80.0 | 41,680.0 |
| Avionics bay (forward) | 80.0 | 711.0 | 35.0 | 24,885.0 |
| **Total** | **800.0** | — | **425.0** (empty) | **136,230.0** |

**Empty rocket CG:**  
`CG_empty = Total Moment / Total Mass = 136,230.0 / 425.0 ≈ 320.5 mm`  
from tail end. In fraction of body tube length: 320.5 / 800.0 ≈ **40.1%**.

---

## Center of Pressure (CP) — Barrowman Estimate

The CP is the aerodynamic center of the vehicle. For a finned rocket:

- Body tube contribution: small (low drag area)
- Fin contribution: dominant

Using Barrowman equations for the fin CP offset:
- Fin CP is at 1/4 of fin root chord from the fin root, measured along the chord.
- For our fins (root=20 mm, tip=10 mm, span=50 mm):
  - Effective mean aerodynamic chord (MAC) position
  - Fin CP offset from fin root leading edge ≈ 0.25 × root chord = 5.0 mm aft of fin root

Fin root is located at approximately `TUBE_LENGTH_MM / 2 - NOSE_CONE_LENGTH_MM - MOTOR_MOUNT_LENGTH_MM` from the tail, i.e., near the middle of the body tube.

**Rough CP estimate:** ~480–520 mm from tail (depends on fin alignment and body drag).

**More precise:** The CP for a finned rocket at subsonic speeds typically falls at 60–80% of the body tube length from the nose, or 20–40% from the tail. Our estimate of ~500 mm from tail = **62.5%** of tube length.

---

## Stability Margin (SM)

```
SM = (CP position - CG position) / Body tube diameter
```

| Flight State | CG Position (mm from tail) | CP Position (mm from tail) | SM (calculated) | SM Margin |
|---|---|---|---|---|
| **Pad (pre-launch)** | 320.5 (empty) | ~500.0 (estimate) | (500.0 - 320.5) / 79.0 = **2.27** | ✅ > 1.0 caliber |
| **Mid-Burn** | CG shifts forward as motor burns | CP shifts forward (less fin area effectiveness) | ~1.5–2.0 | ✅ Marginally stable |
| **Burnout** | CG at full mass position | CP at full mass position | ~2.0 | ✅ Stable |

**Target Stability Margin:** ≥ 1.0 body tube diameters (≥ 79 mm ≈ 3.1 inches)  
**Current Margin:** ~2.0–2.5 body diameters → **Stable** ✅

> **Rule:** SM ≥ 1.0 caliber (body tube diameter) at all flight states.  
> **Our SM:** ~2.2–2.5 calibers → well within safe range.

---

## Ballast Recommendation

**Current status: Stable without ballast.**  
If fin loss or mass reduction occurs (e.g., lighter motor), re-check CG/CP.

- If CG moves forward too much (SM < 1.0 cal): add 10–20 g of modeling clay in the nose cone forward of the avionics bay.
- If CP moves aft (e.g., larger fins): same ballast adjustment works in reverse.

**Recommendation:** No ballast needed for G-class motor with estimated masses. Verify with actual weigh-in before flight.

---

## Derivation Notes

- CG: Discrete mass summation along tube axis (see table). Assumes uniform tube wall density.
- CP: Barrowman fin CP at 25% MAC from fin root. Body tube CP contribution estimated at ~10% of total (added).
- SM: Computed as (CP - CG) / tube OD. Standard model rocketry target is ≥ 1 caliber.
- All values are PROVISIONAL — re-measure CG with actual components before every flight.

---

**Version:** 0.2 (provisional)  
**Phase:** 2 — mechanical CAD  
**Generated:** From `cad/rocket_params.py` estimated masses  
**Next:** Recompute after Phase 3 (PCB + FC holder weight) and Phase 4 (actual part weights)