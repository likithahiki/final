"""
device.py — Simulated device interface for the pump.

No real hardware is controlled here.  Replace the body of ``set_pump`` with
your actual GPIO / serial / MODBUS calls when you have physical hardware.
"""

import time

_PUMP_STATE: dict = {
    "mode": "simulated",
    "last_action": None,
    "last_changed": None,
}


def device_status() -> dict:
    """Return the current (simulated) device state."""
    return {
        "device": "pump",
        "mode": _PUMP_STATE["mode"],
        "last_action": _PUMP_STATE["last_action"],
        "last_changed": _PUMP_STATE["last_changed"],
        "note": (
            "Simulated device only.  "
            "No physical hardware is connected or controlled."
        ),
    }


def set_pump(action: str, duration_seconds: int) -> dict:
    """
    Record a pump command.

    Parameters
    ----------
    action : str
        ``"ON"`` or ``"OFF"``.
    duration_seconds : int
        How long the command should be active (1–30 s).

    Returns
    -------
    dict
        The command record that will be persisted by the caller.
    """
    _PUMP_STATE["last_action"] = action
    _PUMP_STATE["last_changed"] = time.strftime(
        "%Y-%m-%dT%H:%M:%SZ", time.gmtime()
    )

    # ── Replace this comment with real hardware calls ──────────────────────
    # e.g.  GPIO.output(PUMP_PIN, GPIO.HIGH if action == "ON" else GPIO.LOW)
    # ───────────────────────────────────────────────────────────────────────

    return {
        "action": action,
        "duration_seconds": duration_seconds,
        "mode": _PUMP_STATE["mode"],
    }
