from enum import Enum


class TimePrecision(str, Enum):
    """
    Precision levels used by timestamp formatting functions.

    Controls how much detail (from hours down to nanoseconds) is included
    in the resulting human-readable timestamp string.

    Examples (same timestamp, Europe/Berlin timezone):

        HOUR         -> "2026-04-30 14 Europe/Berlin"
        MINUTE       -> "2026-04-30 14:32 Europe/Berlin"
        SECOND       -> "2026-04-30 14:32:45 Europe/Berlin"
        MILLISECOND  -> "2026-04-30 14:32:45.123 Europe/Berlin"
        MICROSECOND  -> "2026-04-30 14:32:45.123456 Europe/Berlin"
        NANOSECOND   -> "2026-04-30 14:32:45.123456789 Europe/Berlin"
    """

    HOUR = "hour"
    """Format with hour precision: `YYYY-MM-DD HH <TZ>`

    Example: `2026-04-30 14 Europe/Berlin`"""

    MINUTE = "minute"
    """Format with minute precision: `YYYY-MM-DD HH:MM <TZ>`

    Example: `2026-04-30 14:32 Europe/Berlin`"""

    SECOND = "second"
    """Format with second precision: `YYYY-MM-DD HH:MM:SS <TZ>`

    Example: `2026-04-30 14:32:45 Europe/Berlin`"""

    MILLISECOND = "millisecond"
    """Format with millisecond precision: `YYYY-MM-DD HH:MM:SS.sss <TZ>`

    Example: `2026-04-30 14:32:45.123 Europe/Berlin`"""

    MICROSECOND = "microsecond"
    """Format with microsecond precision: `YYYY-MM-DD HH:MM:SS.ssssss <TZ>`

    Example: `2026-04-30 14:32:45.123456 Europe/Berlin`"""

    NANOSECOND = "nanosecond"
    """Format with nanosecond precision: `YYYY-MM-DD HH:MM:SS.sssssssss <TZ>`

    Example: `2026-04-30 14:32:45.123456789 Europe/Berlin`"""
