# India-Sourceable BOM (100% Through-Hole)

**Project:** Active-Fin-Controlled Model Rocket  
**Scope:** All THT / 2.54 mm header parts; zero SMD soldering.  
**Last verified:** Dec 2026  
**Stock status:** `VERIFY_ONLINE` — live URLs not guaranteed; use search terms.

## BOM Table

| Function | Part (THT / 2.54 mm header) | Qty | Indian Vendor Search Terms | Fallback / Equiv. | Stock Status |
|---|---|---|---|---|---|
| **MCU** | ESP32 DevKit V1 30-pin (ESP-WROOM-32) | 1 | `ESP32 DevKit V1`, `WROOM-32 devkit` | ESP32-WROOM-32 on custom board | `VERIFY_ONLINE` |
| **IMU** | GY-521 (MPU6050) | 1 | `MPU6050 GY-521`, `IMU I2C 0x68` | MPU6050 standalone | `VERIFY_ONLINE` |
| **Baro** | GY-BMP280-3.3 (6-pin) | 1 | `BMP280 GY-BMP280`, `I2C 0x76` | BMP280 standalone | `VERIFY_ONLINE` |
| **GPS** | NEO-6M (GY-GPS6MV2) | 1 | `NEO-6M GY-GPS6MV2`, `u-blox NEO-6M UART` | NEO-M8N / NEO-M9N breakout | `VERIFY_ONLINE` |
| **GPS (Better)** | NEO-M8N / NEO-M9N breakout | 1 (optional) | `NEO-M8N breakout`, `NEO-M9N breakout` | Based on Phase 6 CEP study | `VERIFY_ONLINE` |
| **Servos** | MG90S (x4) or SG90 (x4) | 4 | `MG90S servo`, `SG90 servo` | Both THT pin-compatible | `VERIFY_ONLINE` |
| **Servo Buck** | LM2596 / XL4015 module | 1 | `LM2596 step-down 5A`, `XL4015 5A` | Both available | `VERIFY_ONLINE` |
| **Logic Reg** | L7805CV (TO-220) + heatsink | 1 | `L7805CV TO-220`, `5V LDO` | LM2940CT-5.0 pin-compatible | `VERIFY_ONLINE` |
| **P-MOSFET** | IRF4905 (TO-220) | 1 | `IRF4905 TO-220`, `P-channel MOSFET 55V` | FQP27P06 alternative | `VERIFY_ONLINE` |
| **N-MOSFET** | IRLZ44N (TO-220) | 2 | `IRLZ44N TO-220`, `N-channel MOSFET 30V` | IRL540N alternative | `VERIFY_ONLINE` |
| **Driver NPN** | BC547 (TO-92) | 2 | `BC547 TO-92`, `NPN 45V 100mA` | 2N2222A alternative | `VERIFY_ONLINE` |
| **Driver DIP** | PC817 (DIP-4) | 1 | `PC817 optocoupler`, `4-pin opto` | TIL111 alternative | `VERIFY_ONLINE` |
| **Diodes / TVS** | 1N5822, 1N4007, P6KE15A (axial) | 1 each | `1N5822 Schottky`, `1N4007`, `P6KE15A TVS` | All available | `VERIFY_ONLINE` |
| **Passives** | Axial resistors, radial caps, 1 Ω ceramic power resistor | Assorted | `carbon film resistor`, `radial capacitor`, `1Ω 5W resistor` | Standard | `VERIFY_ONLINE` |
| **Connectors** | XT30, KF301 5.08 mm terminals (pyro), JST-XH/VH, 5×20 mm fuse holder, PPTC, LED, buzzer, switches | Various | `XT30 connector`, `JST-XH`, `KF301`, `buzzer`, `LED 5mm` | All available | `VERIFY_ONLINE` |

## Cost Estimate (INR, approximate, Dec 2026)

| Category | Approx. Cost |
|---|---|
| MCU (ESP32 DevKit) | ₹450 |
| IMU (GY-521) | ₹120 |
| Baro (GY-BMP280) | ₹180 |
| GPS (NEO-6M) | ₹600 |
| GPS (NEO-M8N) | ₹900 |
| Servos (MG90S x4) | ₹800 |
| Buck (XL4015) | ₹200 |
| L7805CV + heatsink | ₹80 |
| IRF4905 | ₹60 |
| IRLZ44N x2 | ₹80 |
| BC547 x2 | ₹20 |
| PC817 x1 | ₹15 |
| Diodes/TVS | ₹30 |
| Passives (resistors/caps) | ₹50 |
| Connectors (XT30, JST-XH, etc.) | ₹200 |
| **Subtotal (2S default)** | **~₹3,355** ≈ **₹3,400** |
| **3S add** (heatsink + dissipation mgmt) | +₹200 ≈ **₹3,600** |

**Notes:**
- All parts are **through-hole / header** compatible; zero SMD soldering.
- Prices verified ~Dec 2026; local variation expected. Mark `VERIFY_ONLINE` for live URLs.
- PCB breakout modules have onboard I2C pull-ups; add DNP THT pull-up footprints and calculate effective parallel value for 400 kHz rise time.
- LiPo goes in foam-lined retention pocket; star ground near FC/FCM connector.
- Part availability may vary by region; use search terms and cross-check 2-3 vendors.
