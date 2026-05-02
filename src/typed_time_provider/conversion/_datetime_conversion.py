from __future__ import annotations

from datetime import datetime, timezone

from typed_time_provider.shared._constants import (
    NANOSECONDS_IN_MICROSECOND,
    NANOSECONDS_IN_SECOND,
)
from typed_time_provider.shared.types import Nanoseconds


def build_utc_datetime_from_unix_nanoseconds(
    unix_nanoseconds: Nanoseconds,
) -> tuple[datetime, Nanoseconds]:
    """
    Build a UTC datetime and nanosecond remainder from a UNIX nanosecond timestamp.

    Args:
        unix_nanoseconds: UNIX timestamp expressed in nanoseconds.

    Returns:
        UTC datetime with microsecond precision and the original nanosecond
        remainder inside the current second.
    """
    unix_seconds: int
    nanosecond_remainder: int

    unix_seconds, nanosecond_remainder = divmod(
        unix_nanoseconds,
        NANOSECONDS_IN_SECOND,
    )

    microsecond_remainder: int = nanosecond_remainder // NANOSECONDS_IN_MICROSECOND

    utc_datetime: datetime = datetime.fromtimestamp(
        unix_seconds,
        timezone.utc,
    ).replace(microsecond=microsecond_remainder)

    return utc_datetime, Nanoseconds(nanosecond_remainder)
