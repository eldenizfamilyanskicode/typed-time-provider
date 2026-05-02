from __future__ import annotations

from typing import cast

from typed_time_provider.shared._constants import (
    NANOSECONDS_IN_HOUR,
    NANOSECONDS_IN_MICROSECOND,
    NANOSECONDS_IN_MILLISECOND,
    NANOSECONDS_IN_MINUTE,
    NANOSECONDS_IN_SECOND,
)
from typed_time_provider.shared._exceptions import (
    TypedTimeProviderInvalidInputTypeError,
    TypedTimeProviderInvariantViolationError,
)
from typed_time_provider.shared.types import (
    SUPPORTED_TIME_UNIT_TYPES,
    Hours,
    Microseconds,
    Milliseconds,
    Minutes,
    Nanoseconds,
    Seconds,
    TimeUnitType,
)

_SUPPORTED_TIME_UNIT_BASE_TYPE_BY_EXACT_TYPE: dict[type[object], TimeUnitType] = {
    Hours: Hours,
    Minutes: Minutes,
    Seconds: Seconds,
    Milliseconds: Milliseconds,
    Microseconds: Microseconds,
    Nanoseconds: Nanoseconds,
}

_NANOSECONDS_PER_TIME_UNIT_BASE_TYPE: dict[TimeUnitType, int] = {
    Hours: NANOSECONDS_IN_HOUR,
    Minutes: NANOSECONDS_IN_MINUTE,
    Seconds: NANOSECONDS_IN_SECOND,
    Milliseconds: NANOSECONDS_IN_MILLISECOND,
    Microseconds: NANOSECONDS_IN_MICROSECOND,
    Nanoseconds: 1,
}


def get_nanoseconds_per_time_unit_base_type(
    time_unit_base_type: TimeUnitType,
) -> int:
    nanoseconds_per_time_unit: int | None = _NANOSECONDS_PER_TIME_UNIT_BASE_TYPE.get(
        time_unit_base_type
    )

    if nanoseconds_per_time_unit is not None:
        return nanoseconds_per_time_unit

    raise TypedTimeProviderInvariantViolationError(
        f"Unsupported resolved time unit base type. Got: {time_unit_base_type!r}."
    )


def require_supported_time_unit_type(
    time_unit_type: object,
    argument_name: str,
) -> TimeUnitType:
    """
    Return a supported time unit class after runtime validation.

    Subclasses are accepted when they inherit from exactly one supported
    concrete time unit family.
    """
    resolve_supported_time_unit_base_type(
        time_unit_type=time_unit_type,
        argument_name=argument_name,
    )

    return cast(TimeUnitType, time_unit_type)


def resolve_supported_time_unit_base_type(
    time_unit_type: object,
    argument_name: str,
) -> TimeUnitType:
    """
    Resolve a time unit class to its supported concrete base family.

    Examples:
        DurationMicroseconds -> Microseconds
        UnixNanoseconds      -> Nanoseconds

    Raises:
        TypedTimeProviderInvalidInputTypeError:
            If the value is not a class, not a supported time unit subclass,
            or inherits from multiple supported unit families.
    """
    if not isinstance(time_unit_type, type):
        raise TypedTimeProviderInvalidInputTypeError(
            f"Invalid {argument_name}. "
            "Expected time unit class Hours, Minutes, Seconds, Milliseconds, "
            f"Microseconds, or Nanoseconds. Got instance: {time_unit_type!r}."
        )
    exact_time_unit_base_type: TimeUnitType | None = (
        _SUPPORTED_TIME_UNIT_BASE_TYPE_BY_EXACT_TYPE.get(time_unit_type)
    )

    if exact_time_unit_base_type is not None:
        return exact_time_unit_base_type

    matched_time_unit_base_types: list[TimeUnitType] = []
    time_unit_method_resolution_order: tuple[type[object], ...] = time_unit_type.__mro__

    for supported_time_unit_base_type in SUPPORTED_TIME_UNIT_TYPES:
        if supported_time_unit_base_type in time_unit_method_resolution_order:
            matched_time_unit_base_types.append(supported_time_unit_base_type)

    if len(matched_time_unit_base_types) == 1:
        return matched_time_unit_base_types[0]

    if len(matched_time_unit_base_types) == 0:
        raise TypedTimeProviderInvalidInputTypeError(
            f"Invalid {argument_name}. "
            "Expected subclass of Hours, Minutes, Seconds, Milliseconds, "
            f"Microseconds, or Nanoseconds. Got: {time_unit_type!r}."
        )

    raise TypedTimeProviderInvalidInputTypeError(
        f"Ambiguous {argument_name}. "
        "Expected subclass of exactly one supported time unit family. "
        f"Got multiple supported bases: {matched_time_unit_base_types!r}."
    )
