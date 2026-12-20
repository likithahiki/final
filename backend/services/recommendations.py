"""
recommendations.py — Maps analysis flags to actionable prototype suggestions.

These suggestions are illustrative only.  They are not medical or clinical advice.
"""

_RECOMMENDATIONS: dict[str, str] = {
    "temperature_c": (
        "Check the heater plate setting and confirm that the incubator "
        "temperature matches the target. Allow 10–15 minutes for thermal "
        "equilibration before collecting data."
    ),
    "ph": (
        "Inspect the CO₂ level and culture-medium buffer.  A falling pH "
        "usually indicates acid build-up from high metabolic activity or "
        "insufficient fresh medium.  Consider raising flow rate or "
        "replacing the medium."
    ),
    "flow_ml_min": (
        "Zero flow is a critical fault.  Check that the pump is running, "
        "that the tubing is not kinked or disconnected, and that the inlet "
        "reservoir is not empty."
    ),
    "dissolved_oxygen_mg_l": (
        "Low dissolved oxygen can indicate high cell density, reduced "
        "medium oxygenation, or low flow.  Increase the flow rate or "
        "pre-oxygenate the medium before infusion."
    ),
    "pressure_kpa": (
        "High back-pressure may signal a downstream occlusion or a "
        "partially blocked filter.  Inspect the chip outlet, check for "
        "kinks, and reduce the pump flow rate if the pressure limit is "
        "near the chip manufacturer's rating."
    ),
}


def recommendations_for(analysis: dict) -> list[str]:
    """
    Return a list of suggestion strings for every flagged parameter
    in an analysis result produced by ``analyze_reading``.
    """
    seen: set[str] = set()
    out: list[str] = []
    for flag in analysis.get("flags", []):
        param = flag.get("parameter", "")
        if param in _RECOMMENDATIONS and param not in seen:
            seen.add(param)
            out.append(_RECOMMENDATIONS[param])
    return out
