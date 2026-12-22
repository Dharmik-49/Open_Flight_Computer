#!/usr/bin/env python3
"""
fins.py - Fin geometry definitions for model rocket with active fin control.

Defines four symmetric fins with optional trailing-edge flap and pushrod slot.
All dimensions in millimeters; angles in degrees.

Fin types:
  - "fixed": Standard fixed fin with trailing-edge flap and pushrod slot
  - "all_moving": All-moving fin with hinge shaft and horn
  - "canard": Forward canard variant

Default type: "fixed" (trailing-edge flap + pushrod slot)
"""

from math import radians, sin, cos, tan, pi, atan2


def fin_root_to_tip(span_mm: float) -> float:
    """Half-span for symmetric fins: tip-to-tip span / 2."""
    return span_mm / 2


def fin_area_trapezium(root_chord_mm: float, tip_chord_mm: float, root_to_tip_mm: float) -> float:
    """Area of a trapezoidal fin: (root + tip) / 2 * span_half."""
    return (root_chord_mm + tip_chord_mm) / 2 * root_to_tip_mm


def fin_aspect_ratio(span_mm: float, root_chord_mm: float) -> float:
    """Fin aspect ratio = span^2 / area."""
    area = fin_area_trapezium(root_chord_mm, root_chord_mm * 0.5, fin_root_to_tip(span_mm))
    if area == 0:
        return 0
    return span_mm ** 2 / area


def flap_deflection_angle(base_angle_deg: float, flap_factor: float = 1.0) -> float:
    """Apply a flap deflection factor (0 = no flap, 1 = full deflection)."""
    return base_angle_deg * flap_factor


def pushrod_slot_coords(
    fin_root_to_tip: float,
    fin_root_chord: float,
    fin_tip_chord: float,
    slot_width: float = 3.0,
    slot_offset_from_trailing_edge: float = 2.0,
) -> tuple:
    """
    Compute approximate pushrod slot centerline coordinates on a trapezoidal fin.

    Returns (x_start, y_start, x_end, y_end) in millimeters relative to fin root leading edge.
    X is along chord (0 at leading edge, positive toward trailing edge).
    Y is along span (0 at root, positive toward tip).
    """
    # Slot starts at ~2 mm from trailing edge, spans toward leading edge
    total_chord_at_slot = fin_root_chord  # approximate; real taper varies linearly
    x_start = total_chord_at_slot - slot_offset_from_trailing_edge
    x_end = x_start - slot_width

    # Center slot spanwise at 30% of root-to-tip
    y_center = 0.3 * fin_root_to_tip

    return (x_start, -y_center, x_end, y_center)


def all_moving_horn_coords(
    root_chord_mm: float,
    tip_chord_mm: float,
    span_mm: float,
    hinge_offset_deg: float = 0.0,
    horn_length_ratio: float = 1.5,
) -> dict:
    """
    Compute all-moving fin horn/linkage geometry.

    Returns dict with horn geometry and pushrod attachment points.
    """
    root_to_tip = fin_root_to_tip(span_mm)
    area = fin_area_trapezium(root_chord_mm, tip_chord_mm, root_to_tip)

    # Horn length proportional to root chord
    horn_length = root_chord_mm * horn_length_ratio

    # Pushrod attachment point at effective lever arm
    # For a horn at root, effective moment arm ≈ horn_length * cos(deflection)
    # Pushrod pulls at ~70% of horn length from hinge
    pushrod_attach_ratio = 0.7

    return {
        "horn_length_mm": horn_length,
        "pushrod_attach_ratio": pushrod_attach_ratio,
        "root_chord_mm": root_chord_mm,
        "tip_chord_mm": tip_chord_mm,
        "span_mm": span_mm,
        "area_mm2": area,
    }


def canard_wing_coords(
    root_chord_mm: float,
    tip_chord_mm: float,
    span_mm: float,
    sweep_deg: float = 0.0,
) -> dict:
    """
    Compute forward canard wing geometry.

    Canards are mounted forward of the center of gravity.
    """
    root_to_tip = fin_root_to_tip(span_mm)
    area = fin_area_trapezium(root_chord_mm, tip_chord_mm, root_to_tip)

    # Apply leading-edge sweep
    sweep_rad = radians(sweep_deg)
    effective_span = span_mm * cos(sweep_rad)  # projected span perpendicular to airflow

    return {
        "root_chord_mm": root_chord_mm,
        "tip_chord_mm": tip_chord_mm,
        "span_mm": span_mm,
        "effective_span_mm": effective_span,
        "sweep_deg": sweep_deg,
        "area_mm2": area,
    }


# Default fin parameters (matching rocket_params.py defaults)
FIN_DEFAULTS = {
    "type": "fixed",  # "fixed", "all_moving", or "canard"
    "span_mm": 50.0,
    "root_chord_mm": 20.0,
    "tip_chord_mm": 10.0,
    "sweep_deg": 30.0,
    "thickness_mm": 3.0,
    "flap_deflection_deg": 15.0,  # Trailing-edge flap maximum deflection
    "pushrod_slot_width_mm": 3.0,
    "hard_stop_deflection_deg": 15.0,
    "soft_clamp_deflection_deg": 10.0,
}

# Derived defaults
FIN_ROOT_TO_TIP = fin_root_to_tip(FIN_DEFAULTS["span_mm"])
FIN_AREA = fin_area_trapezium(
    FIN_DEFAULTS["root_chord_mm"],
    FIN_DEFAULTS["tip_chord_mm"],
    FIN_ROOT_TO_TIP,
)
FIN_ASPECT = fin_aspect_ratio(FIN_DEFAULTS["span_mm"], FIN_DEFAULTS["root_chord_mm"])

# Pushrod slot coordinates (approximate)
PUSHDRO_SLOT = pushrod_slot_coords(
    FIN_ROOT_TO_TIP,
    FIN_DEFAULTS["root_chord_mm"],
    FIN_DEFAULTS["tip_chord_mm"],
    slot_width=FIN_DEFAULTS["pushrod_slot_width_mm"],
)

# All-moving horn geometry (if type changed)
ALL_MOVING_HORN = all_moving_horn_coords(
    FIN_DEFAULTS["root_chord_mm"],
    FIN_DEFAULTS["tip_chord_mm"],
    FIN_DEFAULTS["span_mm"],
)

# Canard geometry (if type changed)
CANARD_WING = canard_wing_coords(
    FIN_DEFAULTS["root_chord_mm"],
    FIN_DEFAULTS["tip_chord_mm"],
    FIN_DEFAULTS["span_mm"],
    sweep_deg=FIN_DEFAULTS["sweep_deg"],
)

# ---------------------------------------------------------------------------
# TYPE-SPECIFIC EXPORTS
# ---------------------------------------------------------------------------
FIN_TYPE = FIN_DEFAULTS["type"]

if FIN_TYPE == "fixed":
    # Fixed fin: export fin area, flap coords, pushrod slot
    FIN_EXPORT = {
        "type": "fixed",
        "span_mm": FIN_DEFAULTS["span_mm"],
        "root_chord_mm": FIN_DEFAULTS["root_chord_mm"],
        "tip_chord_mm": FIN_DEFAULTS["tip_chord_mm"],
        "sweep_deg": FIN_DEFAULTS["sweep_deg"],
        "thickness_mm": FIN_DEFAULTS["thickness_mm"],
        "area_mm2": FIN_AREA,
        "flap_deflection_deg": FIN_DEFAULTS["flap_deflection_deg"],
        "pushrod_slot": PUSHDRO_SLOT,
        "hard_stop_deflection_deg": FIN_DEFAULTS["hard_stop_deflection_deg"],
        "soft_clamp_deflection_deg": FIN_DEFAULTS["soft_clamp_deflection_deg"],
    }
elif FIN_TYPE == "all_moving":
    FIN_EXPORT = {
        "type": "all_moving",
        **ALL_MOVING_HORN,
        "hard_stop_deflection_deg": FIN_DEFAULTS["hard_stop_deflection_deg"],
        "soft_clamp_deflection_deg": FIN_DEFAULTS["soft_clamp_deflection_deg"],
    }
elif FIN_TYPE == "canard":
    FIN_EXPORT = {
        "type": "canard",
        **CANARD_WING,
        "hard_stop_deflection_deg": FIN_DEFAULTS["hard_stop_deflection_deg"],
        "soft_clamp_deflection_deg": FIN_DEFAULTS["soft_clamp_deflection_deg"],
    }
else:
    raise ValueError(f"Unknown fin type: {FIN_TYPE}")

# ---------------------------------------------------------------------------
# END OF FILE
# ---------------------------------------------------------------------------
# This file is read by cad/airframe.py for fin cutouts and by cad/fcm.py
# for pushrod/horn cutout clearances.
# Edits must propagate: fin area -> mass_stability.md, board_constraints.json