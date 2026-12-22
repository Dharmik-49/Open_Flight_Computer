#!/usr/bin/env python3
"""
fc_holder.py - Flight Controller (FC) avionics sled/holder.

Sized for the FC board envelope (ESP32 DevKit + GY-521, GY-BMP280, NEO-6M GPS)
plus a 2S LiPo pack. Provides positive retention, GPS window, baro static ports,
and external Logic-ARM and Pyro-ARM switch mounts. Sealed forward bulkhead with
pyro terminal pass-throughs.

All dimensions in millimeters; angles in degrees.
"""

from math import radians, cos, sin, atan2, pi


# ---------------------------------------------------------------------------
# FC BOARD ENVELOPE (from rocket_params.py)
# ---------------------------------------------------------------------------
FC_BOARD_LENGTH_MM = 140.0   # ESP32 DevKit + breakouts
FC_BOARD_WIDTH_MM = 60.0
FC_BOARD_HEIGHT_MM = 25.0  # includes socketed modules (MPU6050, BMP280, GPS uart)

# ---------------------------------------------------------------------------
# LiPo ENVELOPE (2S baseline)
# ---------------------------------------------------------------------------
LIPO_LENGTH_MM = 95.0
LIPO_WIDTH_MM = 35.0
LIPO_HEIGHT_MM = 25.0

# ---------------------------------------------------------------------------
# POSITIVE RETENTION: foam strap / rubber bands
# ---------------------------------------------------------------------------
LIPO_RETENTION_FOAM_HEIGHT_MM = 5.0  # Foam pocket depth above LiPo
RETENTION_STRAP_COUNT = 2  # Number of elastic straps around the sled

# ---------------------------------------------------------------------------
# GPS WINDOW (in forward bulkhead, forward of FC holder)
# ---------------------------------------------------------------------------
GPS_WINDOW_DIAMETER_MM = 20.0
GPS_WINDOW_HEIGHT_MM = 12.0  # Vertical opening height

# GPS window position: offset forward from FC holder center by this distance
GPS_WINDOW_FORWARD_OFFSET_MM = 30.0

# ---------------------------------------------------------------------------
# BARO STATIC PORTS (2 holes in forward bulkhead)
# ---------------------------------------------------------------------------
BARO_PORT_DIAMETER_MM = 3.0
BARO_PORT_COUNT = 2
BARO_PORT_SPACING_MM = 15.0  # Center-to-center spacing

# Baro port position: on each side of the central axis, at FC board height/2
BARO_PORT_Y_OFFSET_MM = FC_BOARD_HEIGHT_MM / 2 + 3.0  # Above/below board center

# ---------------------------------------------------------------------------
# Logic-ARM and Pyro-ARM Switch MOUNTS (external, on airframe side)
# ---------------------------------------------------------------------------
LOGIC_ARM_SWITCH_DIAMETER_MM = 16.0
PYRO_ARM_SWITCH_DIAMETER_MM = 16.0

# Switch mount positions: centered on the FC holder width, at edges
LOGIC_ARM_MOUNT_X_MM = FC_BOARD_LENGTH_MM / 2 + 10.0  # Forward of board center
PYRO_ARM_MOUNT_X_MM = -FC_BOARD_LENGTH_MM / 2 - 10.0  # Aft of board center

# Switch mount Y position: centered on board width
LOGIC_ARM_MOUNT_Y_MM = 0.0
PYRO_ARM_MOUNT_Y_MM = 0.0

# ---------------------------------------------------------------------------
# PYRO TERMINAL PASS-THROUGHS (sealed forward bulkhead)
# ---------------------------------------------------------------------------
PYRO_TERMINAL_DIAMETER_MM = 2.5  # Wire + insulation bundle
PYRO_TERMINAL_SPACING_MM = 6.0   # Center-to-center, 2 per pyro channel
PYRO_TERMINAL_ROW_COUNT = 2      # Two rows (PYRO1, PYRO2)

# Terminal row positions (along X, on either side of central axis)
PYRO_TERMINAL_ROW1_X_MM = -8.0   # Aft row (PYRO1)
PYRO_TERMINAL_ROW2_X_MM = 8.0    # Forward row (PYRO2)
PYRO_TERMINAL_Y_MM = 0.0           # Centered on width

# ---------------------------------------------------------------------------
# STANDOFF POSITIONS (screw holes mounting FC holder to centering rings)
# ---------------------------------------------------------------------------
STANDOFF_PCD_MM = 68.0           # Pitch circle diameter
STANDOFF_HOLE_DIAMETER_MM = 3.0  # Mounting hole diameter
STANDOFF_COUNT = 4               # 4 standoffs (corners)
STANDOFF_X_POSITIONS_MM = [  # Along X axis (relative to board center)
    -FC_BOARD_LENGTH_MM / 2 - 5.0,  # Aft row (outside board)
    FC_BOARD_LENGTH_MM / 2 + 5.0,   # Forward row (outside board)
]
STANDOFF_Y_POSITIONS_MM = [  # Along Y axis (relative to board center)
    -FC_BOARD_WIDTH_MM / 2 - 3.0,   # Left side
    FC_BOARD_WIDTH_MM / 2 + 3.0,    # Right side
]

# ---------------------------------------------------------------------------
# FC HOLDER OUTLINE (derived envelope)
# ---------------------------------------------------------------------------
# Overall holder length: board + LiPo + retention + margins
FC_HOLDER_LENGTH_MM = FC_BOARD_LENGTH_MM + LIPO_LENGTH_MM + 10.0  # 10 mm front/back margin

# Overall holder width: board + standoff margins
FC_HOLDER_WIDTH_MM = FC_BOARD_WIDTH_MM + 10.0  # 5 mm each side margin

# Overall holder height: board + LiPO height + retention foam
FC_HOLDER_HEIGHT_MM = max(FC_BOARD_HEIGHT_MM, LIPO_HEIGHT_MM) + LIPO_RETENTION_FOAM_HEIGHT_MM + 5.0

# ---------------------------------------------------------------------------
# DERIVED: cutout for centering ring (inner clear)
# ---------------------------------------------------------------------------
# Centering ring ID from rocket_params.py: 77 mm (for 79 mm tube OD)
CENTERRING_ID_MM = 77.0

# FC holder inner clear diameter (must clear centering ring)
FC_HOLDER_INNER_CLEAR_DIAMETER_MM = max(CENTERRING_ID_MM, LIPO_LENGTH_MM + 10.0)

# ---------------------------------------------------------------------------
# INTERNAL LAYOUT CHECK: ensure board fits with margins
# ---------------------------------------------------------------------------
def check_board_fits(length_mm: float, width_mm: float, height_mm: float) -> bool:
    """Verify that the FC board with LiPo fits within the holder envelope."""
    required_length = FC_BOARD_LENGTH_MM + LIPO_LENGTH_MM + 10.0
    required_width = FC_BOARD_WIDTH_MM + 10.0
    required_height = max(FC_BOARD_HEIGHT_MM, LIPO_HEIGHT_MM) + LIPO_RETENTION_FOAM_HEIGHT_MM + 5.0
    return (length_mm >= required_length and
            width_mm >= required_width and
            height_mm >= required_height)


# ---------------------------------------------------------------------------
# EXPORT LAYOUT DICT (for cad/airframe.py boolean cutouts)
# ---------------------------------------------------------------------------
FC_HOLDER_LAYOUT = {
    "length_mm": FC_HOLDER_LENGTH_MM,
    "width_mm": FC_HOLDER_WIDTH_MM,
    "height_mm": FC_HOLDER_HEIGHT_MM,
    "board_length_mm": FC_BOARD_LENGTH_MM,
    "board_width_mm": FC_BOARD_WIDTH_MM,
    "board_height_mm": FC_BOARD_HEIGHT_MM,
    "lipo_length_mm": LIPO_LENGTH_MM,
    "lipo_width_mm": LIPO_WIDTH_MM,
    "lipo_height_mm": LIPO_HEIGHT_MM,
    "gps_window_diameter_mm": GPS_WINDOW_DIAMETER_MM,
    "gps_window_height_mm": GPS_WINDOW_HEIGHT_MM,
    "gps_window_forward_offset_mm": GPS_WINDOW_FORWARD_OFFSET_MM,
    "baro_port_diameter_mm": BARO_PORT_DIAMETER_MM,
    "baro_port_count": BARO_PORT_COUNT,
    "baro_port_spacing_mm": BARO_PORT_SPACING_MM,
    "baro_port_y_offset_mm": BARO_PORT_Y_OFFSET_MM,
    "logic_arm_switch_diameter_mm": LOGIC_ARM_SWITCH_DIAMETER_MM,
    "pyro_arm_switch_diameter_mm": PYRO_ARM_SWITCH_DIAMETER_MM,
    "logic_arm_mount_x_mm": LOGIC_ARM_MOUNT_X_MM,
    "pyro_arm_mount_x_mm": PYRO_ARM_MOUNT_X_MM,
    "logic_arm_mount_y_mm": LOGIC_ARM_MOUNT_Y_MM,
    "pyro_arm_mount_y_mm": PYRO_ARM_MOUNT_Y_MM,
    "pyro_terminal_diameter_mm": PYRO_TERMINAL_DIAMETER_MM,
    "pyro_terminal_spacing_mm": PYRO_TERMINAL_SPACING_MM,
    "pyro_terminal_row_count": PYRO_TERMINAL_ROW_COUNT,
    "pyro_terminal_row1_x_mm": PYRO_TERMINAL_ROW1_X_MM,
    "pyro_terminal_row2_x_mm": PYRO_TERMINAL_ROW2_X_MM,
    "pyro_terminal_y_mm": PYRO_TERMINAL_Y_MM,
    "standoff_pcd_mm": STANDOFF_PCD_MM,
    "standoff_hole_diameter_mm": STANDOFF_HOLE_DIAMETER_MM,
    "standoff_count": STANDOFF_COUNT,
    "standoff_x_positions_mm": STANDOFF_X_POSITIONS_MM,
    "standoff_y_positions_mm": STANDOFF_Y_POSITIONS_MM,
    "check_board_fits": check_board_fits,
}

# ---------------------------------------------------------------------------
# END OF FILE
# ---------------------------------------------------------------------------
# This file is read by cad/airframe.py for boolean cutouts and by Phase 4/5
# for PCB layout integration. Edits must propagate to board_constraints.json
# and mass_stability.md generation.