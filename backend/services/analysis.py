"""
analysis.py — Rule-based telemetry analysis.

These are configurable prototype thresholds, not clinically or biologically
validated limits.  Adjust the constants to match your experimental protocol.
"""

# ── Thresholds (edit these to match your protocol) ──────────────────────────
TEMP_LO = 35.0          # °C
TEMP_HI = 38.0          # °C
PH_LO = 7.0
PH_HI = 7.6
DO_LO = 4.0             # mg/L — dissolved oxygen low warning
PRESSURE_HI = 50.0      # kPa  — pressure high warning
# ────────────────────────────────────────────────────────────────────────────


def analyze_reading(data: dict) -> dict:
    """
    Return a status dict with per-parameter flags.

    Parameters
    ----------
    data : dict
        Keys: temperature_c, ph, flow_ml_min (opt), dissolved_oxygen_mg_l (opt),
        pressure_kpa (opt), source (opt).
    """
    flags: list[dict] = []

    temp = data["temperature_c"]
    ph = data["ph"]
    flow = data.get("flow_ml_min")
    oxygen = data.get("dissolved_oxygen_mg_l")
    pressure = data.get("pressure_kpa")

    if not TEMP_LO <= temp <= TEMP_HI:
        flags.append({
            "parameter": "temperature_c",
            "level": "warning",
            "message": (
                f"Temperature {temp:.1f} °C is outside the "
                f"{TEMP_LO}–{TEMP_HI} °C prototype band."
            ),
        })

    if not PH_LO <= ph <= PH_HI:
        flags.append({
            "parameter": "ph",
            "level": "warning",
            "message": (
                f"pH {ph:.2f} is outside the {PH_LO}–{PH_HI} prototype band."
            ),
        })

    if flow is not None and flow <= 0:
        flags.append({
            "parameter": "flow_ml_min",
            "level": "critical",
            "message": "No flow reported; inspect tubing, pump and sensor.",
        })

    if oxygen is not None and oxygen < DO_LO:
        flags.append({
            "parameter": "dissolved_oxygen_mg_l",
            "level": "warning",
            "message": (
                f"Dissolved oxygen {oxygen:.2f} mg/L is below the "
                f"{DO_LO} mg/L prototype threshold."
            ),
        })

    if pressure is not None and pressure > PRESSURE_HI:
        flags.append({
            "parameter": "pressure_kpa",
            "level": "warning",
            "message": (
                f"Pressure {pressure:.1f} kPa is above the "
                f"{PRESSURE_HI} kPa prototype threshold."
            ),
        })

    level = "normal"
    if any(x["level"] == "critical" for x in flags):
        level = "critical"
    elif flags:
        level = "warning"

    return {
        "status": level,
        "flag_count": len(flags),
        "flags": flags,
        "summary": (
            "Review flagged readings." if flags
            else "No configured threshold violations detected."
        ),
        "model_note": (
            "Rule-based baseline only. "
            "Validate thresholds with your supervisor and experimental protocol."
        ),
    }
