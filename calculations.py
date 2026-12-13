def calculate_overtime_hours(worked_hours: float, standard_hours: float) -> float:
    """Return hours above the configured daily standard.

    This is a simple prototype calculation, not a legal overtime determination.
    Breaks, weekly limits, collective agreements, shift rules and local law are
    intentionally outside this first version.
    """
    if worked_hours < 0:
        raise ValueError("worked_hours cannot be negative")
    if standard_hours < 0:
        raise ValueError("standard_hours cannot be negative")
    return round(max(0.0, worked_hours - standard_hours), 2)
