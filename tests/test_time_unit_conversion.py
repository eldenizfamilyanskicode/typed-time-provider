from __future__ import annotations

from typing import Protocol, cast

import pytest

from typed_time_provider.conversion import (
    convert_nanoseconds_to_time_unit,
    convert_time_unit_to_nanoseconds,
    get_nanoseconds_per_time_unit_base_type,
    require_supported_time_unit_type,
    resolve_supported_time_unit_base_type,
)
from typed_time_provider.shared._exceptions import (
    TypedTimeProviderInvalidInputTypeError,
    TypedTimeProviderInvariantViolationError,
)
from typed_time_provider.shared.types import (
    Hours,
    Microseconds,
    Milliseconds,
    Minutes,
    Nanoseconds,
    Seconds,
    TimeUnitType,
    TimeUnitValue,
)


class DurationMicroseconds(Microseconds):
    pass


class CapturedNanoseconds(Nanoseconds):
    pass


class UnsupportedInteger(int):
    pass


class AmbiguousTimeUnit(Hours, Minutes):
    pass


class NanosecondsPerTimeUnitFunction(Protocol):
    def __call__(
        self,
        time_unit_base_type: TimeUnitType,
    ) -> int: ...


def test_nanoseconds_per_time_unit_base_type_for_all_units() -> None:
    expected_nanoseconds_by_time_unit_type: dict[TimeUnitType, int] = {}
    expected_nanoseconds_by_time_unit_type[Hours] = 3_600_000_000_000
    expected_nanoseconds_by_time_unit_type[Minutes] = 60_000_000_000
    expected_nanoseconds_by_time_unit_type[Seconds] = 1_000_000_000
    expected_nanoseconds_by_time_unit_type[Milliseconds] = 1_000_000
    expected_nanoseconds_by_time_unit_type[Microseconds] = 1_000
    expected_nanoseconds_by_time_unit_type[Nanoseconds] = 1

    for time_unit_type in expected_nanoseconds_by_time_unit_type:
        expected_nanoseconds: int = expected_nanoseconds_by_time_unit_type[
            time_unit_type
        ]
        actual_nanoseconds: int = get_nanoseconds_per_time_unit_base_type(
            time_unit_type,
        )

        assert actual_nanoseconds == expected_nanoseconds


def test_time_unit_values_convert_to_nanoseconds() -> None:
    assert convert_time_unit_to_nanoseconds(Hours(2)) == Nanoseconds(
        7_200_000_000_000,
    )
    assert convert_time_unit_to_nanoseconds(Minutes(2)) == Nanoseconds(
        120_000_000_000,
    )
    assert convert_time_unit_to_nanoseconds(Seconds(2)) == Nanoseconds(
        2_000_000_000,
    )
    assert convert_time_unit_to_nanoseconds(Milliseconds(2)) == Nanoseconds(
        2_000_000,
    )
    assert convert_time_unit_to_nanoseconds(Microseconds(2)) == Nanoseconds(
        2_000,
    )
    assert convert_time_unit_to_nanoseconds(Nanoseconds(2)) == Nanoseconds(2)


def test_nanoseconds_convert_to_requested_time_units() -> None:
    source_nanoseconds: Nanoseconds = Nanoseconds(3_600_000_000_000)

    assert convert_nanoseconds_to_time_unit(source_nanoseconds, Hours) == Hours(1)
    assert convert_nanoseconds_to_time_unit(source_nanoseconds, Minutes) == Minutes(60)
    assert convert_nanoseconds_to_time_unit(source_nanoseconds, Seconds) == Seconds(
        3_600,
    )
    assert convert_nanoseconds_to_time_unit(
        source_nanoseconds,
        Milliseconds,
    ) == Milliseconds(3_600_000)
    assert convert_nanoseconds_to_time_unit(
        source_nanoseconds,
        Microseconds,
    ) == Microseconds(3_600_000_000)
    assert convert_nanoseconds_to_time_unit(
        source_nanoseconds,
        Nanoseconds,
    ) == Nanoseconds(3_600_000_000_000)


def test_semantic_time_unit_subclasses_are_preserved() -> None:
    converted_microseconds: DurationMicroseconds = convert_nanoseconds_to_time_unit(
        Nanoseconds(2_000),
        DurationMicroseconds,
    )
    converted_nanoseconds: CapturedNanoseconds = convert_nanoseconds_to_time_unit(
        Nanoseconds(2_000),
        CapturedNanoseconds,
    )

    assert type(converted_microseconds) is DurationMicroseconds
    assert converted_microseconds == DurationMicroseconds(2)
    assert type(converted_nanoseconds) is CapturedNanoseconds
    assert converted_nanoseconds == CapturedNanoseconds(2_000)


def test_supported_time_unit_type_resolution_accepts_exact_types_and_subclasses() -> (
    None
):
    assert resolve_supported_time_unit_base_type(Hours, "time_unit_type") is Hours
    assert (
        resolve_supported_time_unit_base_type(
            DurationMicroseconds,
            "time_unit_type",
        )
        is Microseconds
    )
    assert (
        require_supported_time_unit_type(Nanoseconds, "time_unit_type") is Nanoseconds
    )
    assert (
        require_supported_time_unit_type(
            DurationMicroseconds,
            "time_unit_type",
        )
        is DurationMicroseconds
    )


def test_supported_time_unit_type_resolution_rejects_instances() -> None:
    with pytest.raises(TypedTimeProviderInvalidInputTypeError, match="Got instance"):
        resolve_supported_time_unit_base_type(
            Microseconds(1),
            "time_unit_type",
        )


def test_supported_time_unit_type_resolution_rejects_unsupported_classes() -> None:
    with pytest.raises(
        TypedTimeProviderInvalidInputTypeError, match="Expected subclass"
    ):
        resolve_supported_time_unit_base_type(
            UnsupportedInteger,
            "time_unit_type",
        )


def test_supported_time_unit_type_resolution_rejects_ambiguous_subclasses() -> None:
    with pytest.raises(TypedTimeProviderInvalidInputTypeError, match="Ambiguous"):
        resolve_supported_time_unit_base_type(
            AmbiguousTimeUnit,
            "time_unit_type",
        )


def test_require_supported_time_unit_type_rejects_unsupported_classes() -> None:
    with pytest.raises(TypedTimeProviderInvalidInputTypeError):
        require_supported_time_unit_type(
            UnsupportedInteger,
            "time_unit_type",
        )


def test_convert_time_unit_to_nanoseconds_rejects_unsupported_values() -> None:
    unsupported_time_unit_value: TimeUnitValue = cast(TimeUnitValue, object())

    with pytest.raises(TypedTimeProviderInvalidInputTypeError):
        convert_time_unit_to_nanoseconds(unsupported_time_unit_value)


def test_convert_nanoseconds_to_time_unit_rejects_unsupported_target() -> None:
    unsupported_time_unit_type: TimeUnitType = cast(
        TimeUnitType,
        Microseconds(1),
    )

    with pytest.raises(TypedTimeProviderInvalidInputTypeError):
        convert_nanoseconds_to_time_unit(
            Nanoseconds(1),
            unsupported_time_unit_type,
        )


def test_public_nanosecond_resolution_invariant_branch_is_covered() -> None:
    unsupported_time_unit_type: TimeUnitType = cast(TimeUnitType, object)

    with pytest.raises(TypedTimeProviderInvariantViolationError, match="Unsupported"):
        get_nanoseconds_per_time_unit_base_type(unsupported_time_unit_type)


def test_negative_nanoseconds_convert_using_floor_division() -> None:
    converted_seconds: Seconds = convert_nanoseconds_to_time_unit(
        Nanoseconds(-1),
        Seconds,
    )
    converted_milliseconds: Milliseconds = convert_nanoseconds_to_time_unit(
        Nanoseconds(-1),
        Milliseconds,
    )
    converted_microseconds: Microseconds = convert_nanoseconds_to_time_unit(
        Nanoseconds(-1),
        Microseconds,
    )

    assert converted_seconds == Seconds(-1)
    assert converted_milliseconds == Milliseconds(-1)
    assert converted_microseconds == Microseconds(-1)
