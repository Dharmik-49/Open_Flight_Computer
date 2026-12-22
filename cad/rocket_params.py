#!/usr/bin/env python3
"""
rocket_params.py - Parametric model-rocket geometry parameters.
All dimensions are in millimeters unless otherwise noted.
Angles are in degrees unless otherwise noted.

This file is the single source of truth for vehicle geometry.
Phase 2 CAD modules read from this file.
Phase 3/4/5/6 downstream outputs depend on these values.
"""

# ---------------------------------------------------------------------------
# AIRFRAME TUBE PARAMETERS (parametric; default ~3" class)
# ---------------------------------------------------------------------------
DEFAULT_TUBE_ID_MM = 75.0        # Internal diameter of main body tube
DEFAULT_TUBE_OD_MM = 79.0        # External diameter of main body tube
DEFAULT_TUBE_LENGTH_MM = 600.0   # Total main tube length (nose-to-tail, excl. fins)

# Alternative: 65 mm ID preset (smaller airframe)
# DEFAULT_TUBE_ID_MM = 65.0
# DEFAULT_TUBE_OD_MM = 69.0

# ---------------------------------------------------------------------------
# MOTOR MOUNT (plugged, no ejection charge; THT 24 mm default)
# ---------------------------------------------------------------------------
DEFAULT_MOTOR_MOUNT_ID_MM = 24.0       # Inner diameter of motor mount
DEFAULT_MOTOR_MOUNT_OD_MM = 28.0       # Outer diameter of motor mount
DEFAULT_MOTOR_MOUNT_LENGTH_MM = 120.0  # Length of motor mount section
DEFAULT_MOTOR_CLASS_NMS = "G"          # Max Ns; <= 160 N·s
DEFAULT_MOTOR_PROPELLANT_G = 62.5      # Max propellant mass per NAR/Tripoli

# ---------------------------------------------------------------------------
# NOSE CONE PARAMETERS (ogive shape)
# ---------------------------------------------------------------------------
NOSE_CONE_TYPE = "ogive"               # "ogive" or "conic"
NOSE_CONE_LENGTH_MM = 120.0            # Length of ogive nose cone
NOSE_CONE_BASE_RADIUS_MM = None        # Derived from tube OD if None

# ---------------------------------------------------------------------------
# FIN PARAMETERS (4 fins, symmetric)
# ---------------------------------------------------------------------------
FIN_SPAN_MM = 50.0            # Fin tip-to-tip span (full span, i.e., 2 * fin_root_to_tip)
FIN_ROOT_CHORD_MM = 20.0      # Root chord (at motor can / fin can junction)
FIN_TIP_CHORD_MM = 10.0       # Tip chord
FIN_SWEEP_DEG = 30.0          # Leading-edge sweep angle (degrees)
FIN_THICKNESS_MM = 3.0        # Fin airfoil thickness (rectangular approximation)
FIN_MOUNTING_METHOD = "toroidal_fcm"  # "fixed", "all_moving", "canard"
FIN_HARD_STOP_DEG = 15.0      # Mechanical hard-stop deflection limit (each direction)
FIN_SOFT_CLAMP_DEG = 10.0     # Firmware deflection clamp (each direction)
FIN_PUSHROD_HORN_RATIO = 1.5  # Pushrod-to-horn length ratio (effective leverage)

# ---------------------------------------------------------------------------
# SERVO PARAMETERS (MG90S preferred; SG90 fallback)
# ---------------------------------------------------------------------------
DEFAULT_SERVO_TYPE = "MG90S"   # "MG90S" or "SG90"
SERVO_TORQUE_KG_CM_MG90S = 2.2  # At 5 V (derated 50% in firmware -> 1.1 kg·cm)
SERVO_TORQUE_KG_CM_SG90 = 1.8   # At 5 V (derated 50% in firmware -> 0.9 kg·cm)
SERVO_PWM_FREQ_HZ = 50         # 50 Hz for MG90S/SG90
SERVO_MOUNT_EAR_WIDTH_MM = 8.0 # Servo mount ear width (for screw holes)
SERVO_CABLE_SLOT_WIDTH_MM = 3.0 # Width of cable retention slot in FCM ring

# ---------------------------------------------------------------------------
# FCM (Fin Control Module) ANNULAR PARAMETERS
# ---------------------------------------------------------------------------
# FCM annular ring sits BETWEEN motor mount (OD 28.0) and inside tube (ID 75.0)
FCM_OUTER_DIAMETER_MM = 74.8   # FCM OD: fits inside tube ID 75.0 mm (clearance 0.2 mm)
FCM_INNER_DIAMETER_MM = 28.2   # FCM ID: clears motor mount OD 28.0 mm (clearance 0.2 mm)
FCM_THICKNESS_MM = 12.0        # FCM board thickness (with servos)
FCM_SERVO_MOUNT_PCD_MM = 70.0  # Pitch circle diameter for servo mounting holes
FCM_SERVO_HOLE_DIAMETER_MM = 3.5 # Servo mount hole diameter
FCM_STANDOFF_PCD_MM = 68.0     # Pitch circle for standoffs mounting to centering rings
FCM_STANDOFF_HOLE_DIAMETER_MM = 3.0 # Standoff hole diameter
FCM_PUSHROD_EXIT_ANGLE_DEG = 20.0  # Angle of pushrod exit relative to plane

# ---------------------------------------------------------------------------
# FC (Flight Controller) HOLDER / SLED PARAMETERS
# ---------------------------------------------------------------------------
FC_BOARD_LENGTH_MM = 140.0     # Estimated FC board length (ESP32 DevKit + breakouts)
FC_BOARD_WIDTH_MM = 60.0       # Estimated FC board width
FC_BOARD_HEIGHT_MM = 25.0      # Estimated FC board height (components + socketed modules)
LIPO_LENGTH_MM = 95.0          # LiPo pack length (2S 18650 / 21700 cells)
LIPO_WIDTH_MM = 35.0           # LiPo pack width
LIPO_HEIGHT_MM = 25.0          # LiPo pack height
LIPO_RETENTION_FOAM_HEIGHT_MM = 5.0  # Foam pocket height above LiPo

# GPS window parameters (in FC holder forward bulkhead)
GPS_WINDOW_DIAMETER_MM = 20.0  # Circular window for GPS patch antenna
GPS_WINDOW_HEIGHT_MM = 12.0    # Height of window opening

# Baro static port parameters (2 holes, forward bulkhead)
BARO_PORT_DIAMETER_MM = 3.0    # Port hole diameter
BARO_PORT_COUNT = 2            # Number of static ports

# Logic-ARM and Pyro-ARM switch access positions (on airframe side)
LOGIC_ARM_SWITCH_DIAMETER_MM = 16.0  # Switch bezel diameter
PYRO_ARM_SWITCH_DIAMETER_MM = 16.0   # Switch bezel diameter

# ---------------------------------------------------------------------------
# RAIL BUTTON PARAMETERS
# ---------------------------------------------------------------------------
RAIL_BUTTON_DIAMETER_MM = 12.0    # Rail button diameter (rod contact)
RAIL_BUTTON_PROTRUSION_MM = 8.0   # Protrusion into tube (engagement)

# ---------------------------------------------------------------------------
# CENTERING RINGS
# ---------------------------------------------------------------------------
CENTERRING_ID_MM = 28.2      # Centering ring ID (fits over motor mount OD 28.0 mm)
CENTERRING_OD_MM = 74.8      # Centering ring OD (fits inside tube ID 75.0 mm)
CENTERRING_THICKNESS_MM = 3.0 # Thickness of centering ring

# ---------------------------------------------------------------------------
# MASS PROPERTIES (provisional estimates; re-computed each phase)
# ---------------------------------------------------------------------------
# These are PLACEHOLDER values; recalculate after each phase using measured parts.
# Units: grams (g) unless noted otherwise.

EST_EMPTY_MASS_G = 450.0         # Rocket without motor, battery, fins, servo
EST_FIN_MASS_G = 40.0            # All 4 fins + mounting material (birch ply / FRP)
EST_SERVO_MASS_G = 25.0          # One MG90S servo
EST_LIPO_MASS_G = 150.0          # 2S 2500 mAh LiPo (typical)
EST_MOTOR_MASS_G = 45.0          # G-class motor (plugged, no EC)
EST_PAYLOAD_MASS_G = 20.0        # GPS + baro + MCU + misc

# ---------------------------------------------------------------------------
# GUIDANCE & TARGET PARAMETERS (configurable defaults)
# ---------------------------------------------------------------------------
GUIDANCE_MODE = "OFF"            # "OFF" | "PID" | "PN" | "COMBINED"
TARGET_MIN_ALT_AGL_M = 100.0     # Minimum target altitude AGL (meters)
TARGET_MAX_HORIZONTAL_KM = 1.0   # Maximum horizontal range from launch point (km)
MAX_GUIDANCE_ANGLE_DEG = 30.0    # Maximum angle from velocity vector for guidance
GUIDANCE_HARD_TIMEOUT_S = 10.0   # Hard timeout for guidance (seconds)
GUIDANCE_HDOP_GATE_MAX = 2.5     # Maximum HDOP for guidance to stay armed
GUIDANCE_MIN_SATELLITES = 6      # Minimum satellites for guidance

# ---------------------------------------------------------------------------
# DEPLOYMENT PARAMETERS
# ---------------------------------------------------------------------------
MAIN_DEPLOY_ALT_M = 120.0        # Main parachute deploy altitude AGL (meters)
APOGEE_DEPLOY_ALT_M = None       # Derived from motor + mass (baro + accel sanity + timer)

# ---------------------------------------------------------------------------
# DERIVED / CALCULATED VALUES (do not edit directly unless re-deriving)
# ---------------------------------------------------------------------------
# Fin geometry derived values
FIN_ROOT_TO_TIP_MM = FIN_SPAN_MM / 2  # Half-span = root-to-tip for symmetric trapezoid
FIN_AREA_MM2 = (FIN_ROOT_CHORD_MM + FIN_TIP_CHORD_MM) * FIN_ROOT_TO_TIP_MM / 2  # Trapezoid area

# FCM annulus derived
FCM_ANNULUS_AREA_MM2 = (FCM_OUTER_DIAMETER_MM**2 - FCM_INNER_DIAMETER_MM**2) * 3.14159 / 4

# ---------------------------------------------------------------------------
# END OF FILE
# ---------------------------------------------------------------------------
# Edits to this file must propagate downstream:
# - cad/fins.py reads FIN_* values
# - cad/fcm.py reads FCM_* values
# - cad/fc_holder.py reads FC_* values
# - cad/airframe.py reads TUBE_*, MOTOR_*, NOSE_*, FIN_*, CENTERRING_* values
# - docs/mass_stability.md and flutter_servo.md regenerate from these values
# - Phase 3 PCB outline must read cad/output/board_constraints.json
# - Phase 6 simulation must read TARGET_* and GUIDANCE_* values
