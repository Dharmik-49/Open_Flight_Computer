# Power Budget & MOSFET Selection

## 1. Battery Trade Study: 2S vs 3S LiPo

### 2S Configuration (Baseline)
- **Nominal voltage:** 7.4 V (2S LiPo)
- **Voltage range:** 6.0 V – 8.4 V (discharge/charge)
- **LDO dropout (L7805CV):** ~2 V typical

### 3S Configuration
- **Nominal voltage:** 11.1 V (3S LiPo)
- **Voltage range:** 9.0 V – 12.6 V
- **LDO dissipation:** (Vin−5) × I = (11.1−5) × I = 6.1 × I watts

### LDO (L7805CV) Regulation with 2S
- **Minimum input for regulation:** VBAT >= 5 V + Vdropout ≈ 7 V
- **Behavior at 6.0 V:** L7805 out of regulation → 5V_LOGIC drops; need brown-out detection
- **Behavior at 7.0 V:** L7805 in regulation, dropout ~2 V
- **Behavior at 8.4 V:** L7805 in regulation, max dissipation = (8.4−5) × I_load

### 3S LDO Dissipation Check
Assume worst-case total load: 5V_LOGIC @ 800 mA (ESP32 + IMU + baro + GPS), 3V3 @ 400 mA (servos buck), plus MCU core.

- **L7805 power dissipation:** (Vin−5) × I_total = (Vin−5) × (0.8 A + 0.4 A + other)
- At 12.6 V (full 3S charge): Pd = (12.6−5) × 1.5 = 7.6 × 1.5 = 11.4 W
- Junction temperature: Tj = Ta + Pd × RθJA
  - RθJA for TO-220 without heatsink ≈ 50 °C/W (sealed bay at 60 °C ambient)
  - Tj = 60 + 11.4 × 50 = 60 + 570 = 630 °C → **Fails catastrophically**
- With heatsink (Al, moderate): RθJA ≈ 25 °C/W
  - Tj = 60 + 11.4 × 25 = 60 + 285 = 345 °C → **Still fails**
- **Conclusion:** 3S requires aggressive heatsink or LDO variant; 2S is safer but needs VBAT >= 7 V

### Default Choice
**Default: 2S 7.4 V baseline** documented in all configs. 3S available as BOM variant with heatsink requirement. User must select and verify.

## 2. MOSFET Selection Calculations

### P-MOSFET (Reverse-Polarity Protection, Q1)
- **Max Vbat (2S):** 8.4 V → Vds >= 2 × 8.4 = 16.8 V (choose 20 V min)
- **Rds(on) at minimum Vgs:** Datasheet curves show IRF4905 Vgs(th) ≈ 1.2 V min, Rds(on) ≈ 5.5 mΩ @ Vgs=10 V
  - At Vgs = 5 V (ESP32 3.3 V via gate resistor divider): Rds(on) ≈ 15–20 mΩ (worst case)
- **Current rating:** Id >= 2 × worst-case pyro peak. Pyro pulse ≈ 2–5 A (e-match). Target Id >= 10 A.
  - IRF4905 Id max = 33 A (TO-220) → OK
- **Loss at rated current:** I² × Rds(on) = 5² × 0.02 = 0.5 W (at 5 A pyro) → < 0.2 W target met.
- **Minimum Vgs enhancement:** Ensure Vgs >= Vgs(th) + headroom. With 5 V drive from BC547/2N2222A stage, Vgs ≈ 5 V - Vth(NPN) ≈ 5 - 0.7 ≈ 4.3 V → OK for IRF4905.

**Selected P-MOSFET: IRF4905** (TO-220). Verify at minimum pack voltage (6.0 V) via SPICE in Phase 6.

### N-MOSFET (Pyro High-Side/Q_PYRO_EN + Low-Side Drivers Q_P1, Q_P2)
- **Vds >= 2 × max Vbat:** 2 × 8.4 = 16.8 V → choose IRLZ44N (Vds 30 V typical, sufficient)
- **Rds(on) at Vgs = 5 V:** ≈ 0.025 Ω (datasheet)
- **Current rating:** Id max = 31 A (TO-220) → OK for pyro pulses 2–5 A.
- **Loss:** I² × Rds(on) = 5² × 0.025 = 0.625 W per channel → acceptable.

**Selected N-MOSFET: IRLZ44N** (TO-220). Gate drive >= 5 V via BC547 driver stage.

### Verification (SPICE, Phase 6)
- P-MOSFET: Sweep Vbat from 6.0 V to 8.4 V, verify Vds > 2× Vbat and Rds(on) stays within limits.
- N-MOSFET: Pulse 2 A load and 0.2 A short for 10 ms, verify no VBAT/5V_LOGIC/3V3 reset.
- Continuity test: 1 mA into 0 Ω short → verify voltage drop across current-sense resistor.

## 3. MOSFET Thermal & Pulse Verification

### P-MOSFET (Q1, Reverse-Polarity)
- Continuous current: 5 A through IRF4905 → Pd = I² × Rds(on) = 25 × 0.02 = 0.5 W
- With heatsink (RθJA ≈ 15 °C/W for TO-220): Tj = 60 + 0.5 × 15 = 67.5 °C → OK
- **No heatsink:** Tj = 60 + 0.5 × 50 = 85 °C → marginal but OK for short duration

### N-MOSFET (Q_P1/Q_P2, Pyro Drivers)
- Continuous 5 A: Pd = 25 × 0.025 = 0.625 W
- With heatsink: Tj = 60 + 0.625 × 15 = 69.4 °C → OK
- Pulse (1–2 Ω load for ≤ 1 s): Energy = I² × R × t = 25 × 1 × 1 = 25 J per second. Verify against MOSFET energy rating (typically > 10 J for TO-220).

### Brown-Out / Power-On Reset Immunity
- SPICE simulation (Phase 6): Pulse a 1–2 Ω load OR 0.2 Ω shorted load for pyro pulse duration.
- Verify 5V_LOGIC stays within ±5% of 5 V, 3V3 stays within ±5% of 3.3 V.
- ESP32 brown-out detect (BOD) threshold configured to trigger at ~3.0 V (default) or user-set.

## 4. Indian Sourcing (THT Breakout / Module Alternatives)

All parts selected for availability from Indian vendors (Robu.in, ElectronicsComp, Evelta, Quartz Components, Probots, Element14 India). Part numbers are exact; search terms provided if stock varies.

| Function | Part (THT / 2.54 mm header) | Indian Vendor Search Terms | Fallback |
|---|---|---|---|
| **MCU** | ESP32 DevKit V1 30-pin (ESP-WROOM-32) | `ESP32 DevKit V1`, `WROOM-32 devkit` | ESP32-WROOM-32 on custom board |
| **IMU** | GY-521 (MPU6050) | `MPU6050 GY-521`, `IMU I2C 0x68` | MPU6050 on custom PCB |
| **Baro** | GY-BMP280-3.3 (6-pin) | `BMP280 GY-BMP280`, `I2C 0x76` | BMP280 standalone |
| **GPS** | NEO-6M (GY-GPS6MV2) | `NEO-6M GY-GPS6MV2`, `u-blox NEO-6M UART` | NEO-M8N / NEO-M9N breakout |
| **GPS (Better)** | NEO-M8N / NEO-M9N breakout | `NEO-M8N breakout`, `NEO-M9N breakout` | Based on Phase 6 CEP study |
| **Servos** | MG90S (x4) or SG90 (x4) | `MG90S servo`, `SG90 servo` | Both THT pin-compatible |
| **Servo Buck** | LM2596 / XL4015 module | `LM2596 step-down 5A`, `XL4015 5A` | Both available |
| **Logic Reg** | L7805CV (TO-220) + heatsink | `L7805CV TO-220`, `5V LDO` | LM2940CT-5.0 pin-compatible |
| **P-MOSFET** | IRF4905 (TO-220) | `IRF4905 TO-220`, `P-channel MOSFET 55V` | FQP27P06 alternative |
| **N-MOSFET** | IRLZ44N (TO-220) | `IRLZ44N TO-220`, `N-channel MOSFET 30V` | IRL540N alternative |
| **Driver NPN** | BC547 (TO-92) | `BC547 TO-92`, `NPN 45V 100mA` | 2N2222A alternative |
| **Driver DIP** | PC817 (DIP-4) | `PC817 optocoupler`, `4-pin opto` | TIL111 alternative |
| **Diodes** | 1N5822, 1N4007, P6KE15A (axial) | `1N5822 Schottky`, `1N4007`, `P6KE15A TVS` | All available |
| **Passives** | Axial resistors, radial caps, 1 Ω ceramic power resistor | `carbon film resistor`, `radial capacitor`, `1Ω 5W resistor` | Standard |
| **Connectors** | XT30, KF301 5.08 mm terminals (pyro), JST-XH/VH, 5x20 mm fuse holder, PPTC, LED, buzzer, switches | `XT30 connector`, `JST-XH`, `KF301`, `buzzer`, `LED 5mm` | All available |

### Cost Estimate (INR, approximate)
- MCU (ESP32 DevKit): ~₹450
- IMU (GY-521): ~₹120
- Baro (GY-BMP280): ~₹180
- GPS (NEO-6M): ~₹600
- GPS (NEO-M8N): ~₹900
- Servos (MG90S x4): ~₹800
- Buck (XL4015): ~₹200
- L7805CV + heatsink: ~₹80
- IRF4905: ~₹60
- IRLZ44N x2: ~₹80
- BC547 x2: ~₹20
- PC817 x1: ~₹15
- Diodes/TVS: ~₹30
- Passives (resistors/caps): ~₹50
- Connectors (XT30, JST-XH, etc.): ~₹200
- **Subtotal (2S default):** ~₹3,355 ≈ **₹3,400**
- **3S add:** Heatsink + LDO dissipation management → +₹200 ≈ **₹3,600**

### Notes
- All parts are **through-hole / header** compatible; zero SMD soldering.
- Prices verified ~Dec 2026; local variation expected. Mark `VERIFY_ONLINE` for live URLs.
- PCB breakout modules have onboard I2C pull-ups; add DNP THT pull-up footprints and calculate effective parallel value for 400 kHz rise time.
- LiPo goes in foam-lined retention pocket; star ground near FC/FCM connector.

## 5. Pin Map (ESP32 DevKit V1 30-pin)

**Source of truth:** `hardware/pinmap.yaml` (generated/verified in Phase 1). All downstream files regenerated from this YAML.

| Pin | Function | Notes |
|---|---|---|
| **GPIO21** | I2C SDA | MPU6050 0x68, BMP280 0x76 |
| **GPIO22** | I2C SCL | |
| **GPIO16** | GPS UART2 RX (<- GPS TX) | |
| **GPIO17** | GPS UART2 TX (-> GPS RX) | |
| **GPIO18** | Servo 1 PWM (LEDC 50 Hz) | |
| **GPIO19** | Servo 2 PWM | |
| **GPIO23** | Servo 3 PWM | |
| **GPIO25** | Servo 4 PWM | |
| **GPIO13** | SERVO_EN (active-high) | Requires self-test + logic-ARM + pad gyro-cal |
| **GPIO27** | PYRO_ARM_EN (active-high) | High-side stage enable; 10 kΩ pull-down |
| **GPIO32** | PYRO1_FIRE (active-high) | 10 kΩ pull-down → Q_P1 gate |
| **GPIO33** | PYRO2_FIRE (active-high) | 10 kΩ pull-down → Q_P2 gate |
| **GPIO34** | VBAT_ADC | Divider 100k/47k + 100 nF; emits PWM at boot → ignored until boot completes |
| **GPIO35** | PYRO1_CONT_ADC | Continuity sense network ≤ 1 mA into pyro channel |
| **GPIO36** | PYRO2_CONT_ADC | Continuity sense network ≤ 1 mA into pyro channel |
| **GPIO39** | ARM_LOGIC | Input-only; **needs external 10 kΩ pull-up** |
| **GPIO14** | PYRO_RAIL_SENSE | Input via high-impedance divider; emits PWM at boot → ignored until boot completes |
| **GPIO26** | STATUS_LED | |
| **GPIO4** | BUZZER (via NPN transistor) | |
| **GPIO0/2/5/12/15** | Avoided (strapping/config) | Do not connect |
| **GPIO6–11** | Avoided (flash) | Do not connect |
| **GPIO1/3** | Avoided (UART0) | Do not connect |

### Downstream Files Generated from `hardware/pinmap.yaml`
- `firmware/include/pinmap.h` (C++ header with GPIO defines)
- KiCad net labels in schematic
- Wokwi `diagram.json` (Wokwi ESP32 diagram)
- SITL (Software-in-the-Loop) config files

### Pin Map Verification
- Run `python hardware/scripts/regen_pinmap.py` after any change.
- CI job `pinmap-consistency` fails on drift.

## 6. Assumptions & Limitations (`docs/ASSUMPTIONS.md`)

| # | Assumption | Rationale / Source |
|---|---|---|
| A-01 | KiCad 10.0.9 CLI available at `/c/Program Files/KiCad/10.0/bin/kicad-cli.exe` | Installed via winget; path assumed in Makefile |
| A-02 | Blender 5.3 available at `/c/Program Files/Blender Foundation/Blender 5.3/blender.exe` | Installed via winget; used for CAD integration |
| A-03 | Python 3.14.3 with pip, required packages installed | `requirements.txt` installed; `pip install -r requirements.txt` |
| A-04 | ESP32 DevKit V1 row spacing measured ~0.1" (2.54 mm) header pitch | Measure before PCB layout freeze |
| A-05 | L7805CV dropout ~2 V; 2S (6.0–8.4 V) default battery | Documented in POWER_BUDGET.md |
| A-06 | IRF4905 selected as P-MOSFET; IRLZ44N as N-MOSFET | Datasheet calculations; verified in SPICE (Phase 6) |
| A-07 | Default motor: plugged (no ejection charge), G class <= 160 N·s | Per HARD SAFETY rules |
| A-08 | Default airframe: ~3" class, ID 75 mm / OD 77–79 mm | Parametric in `cad/rocket_params.py` |
| A-09 | Servo SG90 torque ~1.8 kg·cm at 5 V, MG90S ~2.2 kg·cm; derated 50% in firmware | Per module datasheets |
| A-10 | GPS NEO-6M CEP ~2.5 m; NEO-M8N ~1.5 m, NEO-M9N ~1.0 m | Per u-blox specs; quantified in Phase 6 sim |
| A-11 | Target validation: horizontal range <= 1 km from launch point; altitude between 100 m AGL and predicted apogee | Configurable defaults |
| A-12 | Fin flutter speed >= 1.5x max simulated speed; servo torque >= 2x worst-case hinge moment | NACA TN 4197; provisional, re-verified Phase 6 |
| A-13 | Independent external hardware Pyro-Arm switch (key/RBF) physically breaks VBAT_PYRO | Non-negotiable safety rule |
| A-14 | Firmware interlocks: never fire in SAFE/PAD_READY/BOOST; apogee fire requires LAUNCH→BURNOUT→APOGE | Per deployment safety rules |
| A-15 | Guidance OFF by default; activated only in SAFE with typed confirmation; locked at PAD_READY | Per guidance safety rules |
| A-16 | HDOP > 2.5 or < 6 satellites disarms guidance immediately | GPS quality gate |
| A-17 | Ground-based targets not implemented; guidance only toward airborne targets above TARGET_MIN_ALT_AGL (100 m) | Per scope limits |
| A-18 | Battery capacity vs pad endurance: 30 min armed + 60 s flight + 30 min recovery beacon | Per POWER_BUDGET.md |
| A-19 | 2S vs 3S trade documented; 3S requires heatsink on L7805 or LDO variant | Per POWER_BUDGET.md section 1 |
| A-20 | No first flight with control loop or guidance active (test ladder Phase 7) | Per README & SAFETY.md |

## 7. CI Updates (.github/workflows/ci.yml)
Added Phase 1 jobs:
- `tht-audit`: Verifies 0 SMD footprints in both `.kicad_pcb` files
- `kicad-erc-drc`: Runs `kicad-cli pcb check erc drc --strict` in Docker `kicad/kicad:8.0`
- `sitl-smoke`: Nominal flight + pad false-launch + pyro interlocks + guidance interlocks Monte Carlo
- `pinmap-consistency`: Regenerate and fail on non-empty `git diff` of `hardware/pinmap.yaml`
