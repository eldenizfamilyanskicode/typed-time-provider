from __future__ import annotations

from typed_time_provider.shared._exceptions import (
    TypedTimeProviderError,
    TypedTimeProviderInvalidInputTypeError,
    TypedTimeProviderInvalidInputValueError,
    TypedTimeProviderInvariantViolationError,
)
from typed_time_provider.shared.types import (
    SUPPORTED_TIME_UNIT_TYPES,
    BaseFormattedTimestamp,
    BaseTimeUnit,
    HourPrecisionFormattedTimestamp,
    Hours,
    MicrosecondPrecisionFormattedTimestamp,
    Microseconds,
    MillisecondPrecisionFormattedTimestamp,
    Milliseconds,
    MinutePrecisionFormattedTimestamp,
    Minutes,
    NanosecondPrecisionFormattedTimestamp,
    Nanoseconds,
    SecondPrecisionFormattedTimestamp,
    Seconds,
    TimePrecision,
)


def test_time_provider_exception_hierarchy() -> None:
    assert issubclass(TypedTimeProviderInvalidInputTypeError, TypedTimeProviderError)
    assert issubclass(TypedTimeProviderInvalidInputTypeError, TypeError)
    assert issubclass(TypedTimeProviderInvalidInputValueError, TypedTimeProviderError)
    assert issubclass(TypedTimeProviderInvalidInputValueError, ValueError)
    assert issubclass(TypedTimeProviderInvariantViolationError, TypedTimeProviderError)


def test_typed_time_unit_values_behave_as_ints() -> None:
    hour_value: Hours = Hours(1)
    minute_value: Minutes = Minutes(2)
    second_value: Seconds = Seconds(3)
    millisecond_value: Milliseconds = Milliseconds(4)
    microsecond_value: Microseconds = Microseconds(5)
    nanosecond_value: Nanoseconds = Nanoseconds(6)

    assert isinstance(hour_value, BaseTimeUnit)
    assert int(hour_value) == 1
    assert int(minute_value) == 2
    assert int(second_value) == 3
    assert int(millisecond_value) == 4
    assert int(microsecond_value) == 5
    assert int(nanosecond_value) == 6


def test_supported_time_unit_types_are_ordered_from_coarse_to_fine() -> None:
    assert SUPPORTED_TIME_UNIT_TYPES == (
        Hours,
        Minutes,
        Seconds,
        Milliseconds,
        Microseconds,
        Nanoseconds,
    )


def test_formatted_timestamp_values_behave_as_strings() -> None:
    hour_timestamp: HourPrecisionFormattedTimestamp = HourPrecisionFormattedTimestamp(
        "2026-04-30 14 UTC"
    )
    minute_timestamp: MinutePrecisionFormattedTimestamp = (
        MinutePrecisionFormattedTimestamp("2026-04-30 14:32 UTC")
    )
    second_timestamp: SecondPrecisionFormattedTimestamp = (
        SecondPrecisionFormattedTimestamp("2026-04-30 14:32:45 UTC")
    )
    millisecond_timestamp: MillisecondPrecisionFormattedTimestamp = (
        MillisecondPrecisionFormattedTimestamp("2026-04-30 14:32:45.123 UTC")
    )
    microsecond_timestamp: MicrosecondPrecisionFormattedTimestamp = (
        MicrosecondPrecisionFormattedTimestamp("2026-04-30 14:32:45.123456 UTC")
    )
    nanosecond_timestamp: NanosecondPrecisionFormattedTimestamp = (
        NanosecondPrecisionFormattedTimestamp("2026-04-30 14:32:45.123456789 UTC")
    )

    assert isinstance(hour_timestamp, BaseFormattedTimestamp)
    assert str(hour_timestamp) == "2026-04-30 14 UTC"
    assert str(minute_timestamp) == "2026-04-30 14:32 UTC"
    assert str(second_timestamp) == "2026-04-30 14:32:45 UTC"
    assert str(millisecond_timestamp) == "2026-04-30 14:32:45.123 UTC"
    assert str(microsecond_timestamp) == "2026-04-30 14:32:45.123456 UTC"
    assert str(nanosecond_timestamp) == "2026-04-30 14:32:45.123456789 UTC"


def test_time_precision_values_are_stable_public_contract() -> None:
    assert TimePrecision.HOUR.value == "hour"
    assert TimePrecision.MINUTE.value == "minute"
    assert TimePrecision.SECOND.value == "second"
    assert TimePrecision.MILLISECOND.value == "millisecond"
    assert TimePrecision.MICROSECOND.value == "microsecond"
    assert TimePrecision.NANOSECOND.value == "nanosecond"
