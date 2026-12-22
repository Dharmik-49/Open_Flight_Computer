#!/usr/bin/env python3
"""
airframe.py - Rocket airframe parametric geometry.

Defines: body tubes, motor mount (plugged), centering rings, rail buttons,
recovery bay, nose cone (ogive), and shoulder/ shock-cord anchors.

All dimensions in millimeters; angles in degrees.
This is the primary CAD module read by cad/output/board_constraints.json
and used in boolean interference checks.
"""

from math import radians, cos, sin, atan2, sqrt, pi


# ---------------------------------------------------------------------------
# BODY TUBE PARAMETERS (from rocket_params.py)
# ---------------------------------------------------------------------------
TUBE_ID_MM = 75.0       # Internal diameter of main body tube
TUBE_OD_MM = 79.0       # External diameter of main body tube
TUBE_LENGTH_MM = 600.0  # Total main tube length (nose-to-tail, excl. fins)

# ---------------------------------------------------------------------------
# MOTOR MOUNT (plugged, no ejection charge; all THT)
# ---------------------------------------------------------------------------
MOTOR_MOUNT_ID_MM = 24.0       # Inner diameter of motor mount section
MOTOR_MOUNT_OD_MM = 28.0       # Outer diameter of motor mount section
MOTOR_MOUNT_LENGTH_MM = 120.0  # Length of motor mount (inside tube)
MOTOR_CLASS_NMS = "G"          # Max impulse class

# The motor mount is a shorter tube with ID=24, OD=28, length=120mm
# it sits at the tail end, glued inline with the body tube.
# After the motor mount, the remaining tube is for the recovery bay.

# ---------------------------------------------------------------------------
# CENTERING RINGS (4 total: 2 motor/mount interfaces, 2 recovery bay)
# ---------------------------------------------------------------------------
CENTERRING_ID_MM = 28.2      # ID: clears motor mount OD 28.0 mm
CENTERRING_OD_MM = 74.8      # OD: fits inside tube ID 75.0 mm
CENTERRING_THICKNESS_MM = 3.0  # Typical thickness

# Centering ring positions along the tube
# Motor mount centering ring: immediately forward of motor mount
MOTOR_MOUNT_CR_POSITION_MM = 20.0  # Distance from tail end to CR

# Recovery bay centering rings: one forward of motor mount, one aft of nose cone shoulder
RECOVERY_BAY_CR1_POSITION_MM = 100.0  # From tail end
RECOVERY_BAY_CR2_POSITION_MM = None   # Will be derived from nose cone length + tube length

# ---------------------------------------------------------------------------
# RAIL BUTTONS (2 buttons, symmetric, at tube ends)
# ---------------------------------------------------------------------------
RAIL_BUTTON_DIAMETER_MM = 12.0    # Contact diameter with launch rod
RAIL_BUTTON_PROTRUSION_MM = 8.0   # How far they protrude into the tube
RAIL_BUTTON_Z_SPACING_MM = 180.0  # Vertical spacing between the two buttons

# Button positions: at each end of the tube, centered laterally
# Button 1: tail end, Button 2: nose end
RAIL_BUTTON_TAIL_X_MM = -TUBE_LENGTH_MM / 2 + RAIL_BUTTON_PROTRUSION_MM
RAIL_BUTTON_NOSE_X_MM = TUBE_LENGTH_MM / 2 - RAIL_BUTTON_PROTRUSION_MM
RAIL_BUTTON_Y_MM = 0.0  # Centered on tube axis

# ---------------------------------------------------------------------------
# NOSE CONE (ogive shape; derived from tube OD)
# ---------------------------------------------------------------------------
NOSE_CONE_TYPE = "ogive"       # "ogive" or "conic"
NOSE_CONE_LENGTH_MM = 120.0    # Ogive length (given in rocket_params.py)
NOSE_CONE_BASE_RADIUS_MM = TUBE_OD_MM / 2  # Derived from body tube OD

# Ogive nose cone radius parameter (for x^2 + y^2 = 2*R*z - z^2 derivation)
# For a true ogive, the shoulder radius R_shoulder = (L^2 + R_base^2) / (2*L)
NOSE_SHOULDER_RADIUS_MM = (NOSE_CONE_LENGTH_MM**2 + NOSE_CONE_BASE_RADIUS_MM**2) / (2 * NOSE_CONE_LENGTH_MM)

# ---------------------------------------------------------------------------
# SHOCK CORD ANCHORS (internal, at nose cone shoulder)
# ---------------------------------------------------------------------------
SHOCK_CORD_DIAMETER_MM = 6.0   # Shock cord diameter
SHOCK_CORD_MARGIN_MM = 3.0     # Margin around cord in anchor hole

# Anchor hole diameter: cord diameter + margin
SHOCK_CORD_ANCHOR_HOLE_DIAMETER_MM = SHOCK_CORD_DIAMETER_MM + SHOCK_CORD_MARGIN_MM

# Anchor position: at nose cone shoulder, radial distance from tube center
SHOCK_CORD_ANCHOR_RADIUS_MM = (TUBE_OD_MM - SHOCK_CORD_DIAMETER_MM) / 2

# ---------------------------------------------------------------------------
# RECOVERY BAY PARAMETERS
# ---------------------------------------------------------------------------
RECOVERY_BAY_LENGTH_MM = 80.0  # Length from CR2 to nose shoulder
RECOVERY_BAY_DIAMETER_MM = TUBE_ID_MM  # Internal diameter = tube ID

# Parachute stowage volume estimate (provisional)
MAIN_CHUTE_DIAMETER_MM = 300.0  # Main parachute stowed diameter
DROGUE_CHUTE_DIAMETER_MM = 150.0  # Drogue parachute stowed diameter

# ---------------------------------------------------------------------------
# DERIVED VALUES (do not edit directly unless re-deriving geometry)
# ---------------------------------------------------------------------------

# Ogive nose cone profile: z(x) = L * (1 - sqrt(1 - (x/R)^2))
# where x is distance from shoulder (0 at shoulder, L at tip), R is shoulder radius

# Nose cone surface area approximation (lateral only, excluding base)
# A ≈ pi * R_shoulder * L (developable surface approximation)
NOSE_CONE_LATERAL_AREA_MM2 = pi * NOSE_SHOULDER_RADIUS_MM * NOSE_CONE_LENGTH_MM

# Total body tube lateral area (cylindrical, excl. ends)
TUBE_LATERAL_AREA_MM2 = pi * TUBE_OD_MM * TUBE_LENGTH_MM

# ---------------------------------------------------------------------------
# TYPE EXPORTS (for cad/output/board_constraints.json generation)
# ---------------------------------------------------------------------------
AIRFRAME_EXPORT = {
    "tube_id_mm": TUBE_ID_MM,
    "tube_od_mm": TUBE_OD_MM,
    "tube_length_mm": TUBE_LENGTH_MM,
    "motor_mount_id_mm": MOTOR_MOUNT_ID_MM,
    "motor_mount_od_mm": MOTOR_MOUNT_OD_MM,
    "motor_mount_length_mm": MOTOR_MOUNT_LENGTH_MM,
    "centering_ring_id_mm": CENTERRING_ID_MM,
    "centering_ring_od_mm": CENTERRING_OD_MM,
    "centering_ring_thickness_mm": CENTERRING_THICKNESS_MM,
    "rail_button_diameter_mm": RAIL_BUTTON_DIAMETER_MM,
    "rail_button_protrusion_mm": RAIL_BUTTON_PROTRUSION_MM,
    "rail_button_tail_x_mm": RAIL_BUTTON_TAIL_X_MM,
    "rail_button_nose_x_mm": RAIL_BUTTON_NOSE_X_MM,
    "rail_button_y_mm": RAIL_BUTTON_Y_MM,
    "nose_cone_type": NOSE_CONE_TYPE,
    "nose_cone_length_mm": NOSE_CONE_LENGTH_MM,
    "nose_cone_base_radius_mm": NOSE_CONE_BASE_RADIUS_MM,
    "nose_shoulder_radius_mm": NOSE_SHOULDER_RADIUS_MM,
    "nose_cone_lateral_area_mm2": NOSE_CONE_LATERAL_AREA_MM2,
    "shock_cord_diameter_mm": SHOCK_CORD_DIAMETER_MM,
    "shock_cord_anchor_hole_diameter_mm": SHOCK_CORD_ANCHOR_HOLE_DIAMETER_MM,
    "shock_cord_anchor_radius_mm": SHOCK_CORD_ANCHOR_RADIUS_MM,
    "recovery_bay_length_mm": RECOVERY_BAY_LENGTH_MM,
    "recovery_bay_diameter_mm": RECOVERY_BAY_DIAMETER_MM,
    "main_chute_diameter_mm": MAIN_CHUTE_DIAMETER_MM,
    "drogue_chute_diameter_mm": DROGUE_CHUTE_DIAMETER_MM,
    "tube_lateral_area_mm2": TUBE_LATERAL_AREA_MM2,
}


# ---------------------------------------------------------------------------
# GEOMETRY VERIFICATION
# ---------------------------------------------------------------------------
def verify_tube_clearances() -> dict:
    """Verify that derived clearances are physically sensible."""
    checks = {}

    # Motor mount must fit inside tube
    checks["motor_mount_fits_in_tube"] = MOTOR_MOUNT_OD_MM < TUBE_OD_MM

    # Centering ring must fit inside tube
    checks["centering_ring_fits_in_tube"] = CENTERRING_OD_MM <= TUBE_OD_MM

    # Centering ring ID must clear motor mount OD
    checks["cr_clears_motor_mount"] = CENTERRING_ID_MM > MOTOR_MOUNT_OD_MM

    # Nose cone base radius matches tube OD
    checks["nose_base_tube_match"] = abs(NOSE_CONE_BASE_RADIUS_MM - TUBE_OD_MM / 2) < 1.0

    # Rail buttons don't collide (they're at opposite ends)
    checks["no_rail_button_collision"] = (
        RAIL_BUTTON_TAIL_X_MM < 0 < RAIL_BUTTON_NOSE_X_MM
    )

    return checks


# Run verification on import
_VERIFICATION = verify_tube_clearances()

# ---------------------------------------------------------------------------
# END OF FILE
# ---------------------------------------------------------------------------
# This file is the primary airframe geometry definition.
# Read by cad/output/board_constraints.json generator and by Phase 6 simulation.
# Edits propagate to: mass_stability.md, board_constraints.json, fin cutouts in fins.py