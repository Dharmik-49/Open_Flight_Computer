# Assumptions & Limitations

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
