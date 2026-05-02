"""
Internal conversion and formatting helpers for clock providers.

The helpers keep unit conversion, timezone conversion, and timestamp formatting
outside concrete provider classes so the providers stay small and DI-friendly.
"""

from __future__ import annotations

from datetime import datetime

from typed_time_provider.shared._constants import (
    NANOSECONDS_IN_MICROSECOND,
    NANOSECONDS_IN_MILLISECOND,
)
from typed_time_provider.shared._exceptions import (
    TypedTimeProviderInvalidInputValueError,
)
from typed_time_provider.shared.types import (
    BaseFormattedTimestamp,
    HourPrecisionFormattedTimestamp,
    MicrosecondPrecisionFormattedTimestamp,
    MillisecondPrecisionFormattedTimestamp,
    MinutePrecisionFormattedTimestamp,
    NanosecondPrecisionFormattedTimestamp,
    Nanoseconds,
    SecondPrecisionFormattedTimestamp,
    TimePrecision,
)


def format_datetime_with_precision(
    user_datetime: datetime,
    nanosecond_remainder: Nanoseconds,
    timezone_label: str,
    return_precision: TimePrecision,
) -> BaseFormattedTimestamp:
    """
    Format a datetime using the requested timestamp precision.

    Args:
        user_datetime: Datetime already converted to the target timezone.
        nanosecond_remainder: Nanosecond remainder inside the current second.
        timezone_label: Label appended to the formatted timestamp.
        return_precision: Desired output precision.

    Returns:
        Typed formatted timestamp string matching the requested precision.

    Raises:
        TypedTimeProviderInvalidInputValueError: If the precision value is unsupported.
    """
    if return_precision is TimePrecision.HOUR:
        hour_precision_value: str = user_datetime.strftime("%Y-%m-%d %H")
        return HourPrecisionFormattedTimestamp(
            hour_precision_value + f" {timezone_label}"
        )

    if return_precision is TimePrecision.MINUTE:
        minute_precision_value: str = user_datetime.strftime("%Y-%m-%d %H:%M")
        return MinutePrecisionFormattedTimestamp(
            minute_precision_value + f" {timezone_label}"
        )

    if return_precision is TimePrecision.SECOND:
        second_precision_value: str = user_datetime.strftime("%Y-%m-%d %H:%M:%S")
        return SecondPrecisionFormattedTimestamp(
            second_precision_value + f" {timezone_label}"
        )

    if return_precision is TimePrecision.MILLISECOND:
        millisecond_value: int = nanosecond_remainder // NANOSECONDS_IN_MILLISECOND
        millisecond_precision_value: str = (
            user_datetime.strftime("%Y-%m-%d %H:%M:%S") + f".{millisecond_value:03d}"
        )
        return MillisecondPrecisionFormattedTimestamp(
            millisecond_precision_value + f" {timezone_label}"
        )

    if return_precision is TimePrecision.MICROSECOND:
        microsecond_value: int = nanosecond_remainder // NANOSECONDS_IN_MICROSECOND
        microsecond_precision_value: str = (
            user_datetime.strftime("%Y-%m-%d %H:%M:%S") + f".{microsecond_value:06d}"
        )
        return MicrosecondPrecisionFormattedTimestamp(
            microsecond_precision_value + f" {timezone_label}"
        )

    if return_precision is TimePrecision.NANOSECOND:
        nanosecond_precision_value: str = (
            user_datetime.strftime("%Y-%m-%d %H:%M:%S") + f".{nanosecond_remainder:09d}"
        )
        return NanosecondPrecisionFormattedTimestamp(
            nanosecond_precision_value + f" {timezone_label}"
        )

    raise TypedTimeProviderInvalidInputValueError(
        "Unsupported time precision. "
        f"Expected TimePrecision enum value. Got: {return_precision!r}."
    )
