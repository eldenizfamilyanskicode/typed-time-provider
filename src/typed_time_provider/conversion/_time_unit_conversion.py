from __future__ import annotations

from typing import cast, overload

from typed_time_provider.conversion._time_unit_resolution import (
    get_nanoseconds_per_time_unit_base_type,
    resolve_supported_time_unit_base_type,
)
from typed_time_provider.shared.types import (
    Nanoseconds,
    RequestedHours,
    RequestedMicroseconds,
    RequestedMilliseconds,
    RequestedMinutes,
    RequestedNanoseconds,
    RequestedSeconds,
    TimeUnitType,
    TimeUnitValue,
)


@overload
def convert_nanoseconds_to_time_unit(
    nanoseconds: Nanoseconds,
    time_unit_type: type[RequestedHours],
) -> RequestedHours: ...


@overload
def convert_nanoseconds_to_time_unit(
    nanoseconds: Nanoseconds,
    time_unit_type: type[RequestedMinutes],
) -> RequestedMinutes: ...


@overload
def convert_nanoseconds_to_time_unit(
    nanoseconds: Nanoseconds,
    time_unit_type: type[RequestedSeconds],
) -> RequestedSeconds: ...


@overload
def convert_nanoseconds_to_time_unit(
    nanoseconds: Nanoseconds,
    time_unit_type: type[RequestedMilliseconds],
) -> RequestedMilliseconds: ...


@overload
def convert_nanoseconds_to_time_unit(
    nanoseconds: Nanoseconds,
    time_unit_type: type[RequestedMicroseconds],
) -> RequestedMicroseconds: ...


@overload
def convert_nanoseconds_to_time_unit(
    nanoseconds: Nanoseconds,
    time_unit_type: type[RequestedNanoseconds],
) -> RequestedNanoseconds: ...


@overload
def convert_nanoseconds_to_time_unit(
    nanoseconds: Nanoseconds,
    time_unit_type: TimeUnitType,
) -> TimeUnitValue: ...


def convert_nanoseconds_to_time_unit(
    nanoseconds: Nanoseconds,
    time_unit_type: object,
) -> TimeUnitValue:
    """
    Convert a typed nanosecond value to the requested typed time unit.

    Subclasses are supported intentionally. This allows application code to define
    semantic units such as DurationMicroseconds or TimestampMicroseconds.

    Args:
        nanoseconds: Source value expressed as typed nanoseconds.
        time_unit_type: Target typed time unit class.

    Returns:
        Value converted to the requested typed time unit.

    Raises:
        TypedTimeProviderInvalidInputTypeError: If time_unit_type is not a supported
            time unit class.
    """
    supported_time_unit_base_type: TimeUnitType = resolve_supported_time_unit_base_type(
        time_unit_type=time_unit_type,
        argument_name="time_unit_type",
    )
    supported_time_unit_type: TimeUnitType = cast(TimeUnitType, time_unit_type)

    nanoseconds_per_time_unit: int = get_nanoseconds_per_time_unit_base_type(
        time_unit_base_type=supported_time_unit_base_type,
    )
    converted_time_unit_value: int = nanoseconds // nanoseconds_per_time_unit

    return supported_time_unit_type(converted_time_unit_value)


def convert_time_unit_to_nanoseconds(
    time_unit_value: TimeUnitValue,
) -> Nanoseconds:
    """
    Convert a supported typed time value to nanoseconds.

    Args:
        time_unit_value: Typed time value in any supported unit.

    Returns:
        Equivalent value expressed as typed nanoseconds.

    Raises:
        TypedTimeProviderInvalidInputTypeError: If the input value type is unsupported.
    """
    supported_time_unit_base_type: TimeUnitType = resolve_supported_time_unit_base_type(
        time_unit_type=type(time_unit_value),
        argument_name="time_unit_value",
    )
    nanoseconds_per_time_unit: int = get_nanoseconds_per_time_unit_base_type(
        time_unit_base_type=supported_time_unit_base_type,
    )

    return Nanoseconds(time_unit_value * nanoseconds_per_time_unit)
