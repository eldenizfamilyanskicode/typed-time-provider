from __future__ import annotations

from collections.abc import Callable
from typing import cast

import pytest

from typed_time_provider.monotonic_clock import MonotonicClock
from typed_time_provider.shared._exceptions import (
    TypedTimeProviderInvalidInputTypeError,
    TypedTimeProviderInvalidInputValueError,
)
from typed_time_provider.shared.types import (
    Microseconds,
    Milliseconds,
    Nanoseconds,
    Seconds,
    TimeUnitType,
    TimeUnitValue,
)


class SemanticNanoseconds(Nanoseconds):
    pass


def build_monotonic_nanosecond_factory(
    produced_nanoseconds: int,
) -> Callable[[], int]:
    def monotonic_nanosecond_factory() -> int:
        return produced_nanoseconds

    return monotonic_nanosecond_factory


def test_monotonic_clock_returns_default_and_requested_units() -> None:
    monotonic_nanosecond_factory: Callable[[], int] = (
        build_monotonic_nanosecond_factory(2_500)
    )
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=monotonic_nanosecond_factory,
    )

    default_timer_value: Nanoseconds = monotonic_clock.now_monotonic()
    explicit_microseconds_timer_value: Microseconds = monotonic_clock.now_monotonic(
        Microseconds,
    )

    assert default_timer_value == Nanoseconds(2_500)
    assert explicit_microseconds_timer_value == Microseconds(2)
    assert monotonic_clock.preferred_time_unit_type is Nanoseconds
    assert monotonic_clock.monotonic_nanosecond_factory is monotonic_nanosecond_factory


def test_monotonic_clock_preserves_semantic_default_unit_subclass() -> None:
    monotonic_clock: MonotonicClock[SemanticNanoseconds] = MonotonicClock(
        preferred_time_unit_type=SemanticNanoseconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(10),
    )

    default_timer_value: SemanticNanoseconds = monotonic_clock.now_monotonic()

    assert type(default_timer_value) is SemanticNanoseconds
    assert default_timer_value == SemanticNanoseconds(10)


def test_monotonic_clock_returns_shifted_timer_value_with_delta() -> None:
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(
            1_000_000_000,
        ),
    )

    default_shifted_timer_value: Nanoseconds = monotonic_clock.now_monotonic_with_delta(
        Milliseconds(10),
    )
    explicit_shifted_timer_value: Milliseconds = (
        monotonic_clock.now_monotonic_with_delta(
            Milliseconds(10),
            Milliseconds,
        )
    )

    assert default_shifted_timer_value == Nanoseconds(1_010_000_000)
    assert explicit_shifted_timer_value == Milliseconds(1_010)


def test_monotonic_clock_accepts_negative_delta() -> None:
    monotonic_clock: MonotonicClock[Seconds] = MonotonicClock(
        preferred_time_unit_type=Seconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(
            2_000_000_000,
        ),
    )

    shifted_timer_value: Seconds = monotonic_clock.now_monotonic_with_delta(
        Seconds(-1),
    )

    assert shifted_timer_value == Seconds(1)


def test_monotonic_clock_calculates_elapsed_duration() -> None:
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(5_000),
    )

    default_elapsed_time: Nanoseconds = monotonic_clock.elapsed_since(
        Microseconds(3),
    )
    explicit_elapsed_time: Microseconds = monotonic_clock.elapsed_since(
        Nanoseconds(3_000),
        Microseconds,
    )

    assert default_elapsed_time == Nanoseconds(2_000)
    assert explicit_elapsed_time == Microseconds(2)


def test_monotonic_clock_rejects_elapsed_start_from_future() -> None:
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(5_000),
    )

    with pytest.raises(TypedTimeProviderInvalidInputValueError, match="start value"):
        monotonic_clock.elapsed_since(Nanoseconds(5_001))


def test_monotonic_clock_checks_elapsed_duration() -> None:
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(10_000),
    )

    elapsed_for_required_duration: bool = monotonic_clock.has_elapsed_since(
        Microseconds(2),
        Microseconds(8),
    )
    not_elapsed_for_required_duration: bool = monotonic_clock.has_elapsed_since(
        Microseconds(2),
        Microseconds(9),
    )

    assert elapsed_for_required_duration is True
    assert not_elapsed_for_required_duration is False


def test_monotonic_clock_rejects_negative_required_elapsed_time() -> None:
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(10_000),
    )

    with pytest.raises(TypedTimeProviderInvalidInputValueError, match="elapsed_time"):
        monotonic_clock.has_elapsed_since(
            Nanoseconds(1),
            Nanoseconds(-1),
        )


def test_monotonic_clock_rejects_elapsed_check_start_from_future() -> None:
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(10_000),
    )

    with pytest.raises(TypedTimeProviderInvalidInputValueError, match="start value"):
        monotonic_clock.has_elapsed_since(
            Nanoseconds(10_001),
            Nanoseconds(1),
        )


def test_monotonic_clock_checks_deadline() -> None:
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(10_000),
    )

    reached_deadline: bool = monotonic_clock.is_deadline_reached(
        Nanoseconds(10_000),
    )
    unreached_deadline: bool = monotonic_clock.is_deadline_reached(
        Nanoseconds(10_001),
    )

    assert reached_deadline is True
    assert unreached_deadline is False


def test_monotonic_clock_rejects_negative_deadline() -> None:
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(10_000),
    )

    with pytest.raises(TypedTimeProviderInvalidInputValueError, match="deadline_time"):
        monotonic_clock.is_deadline_reached(Nanoseconds(-1))


def test_monotonic_clock_rejects_invalid_preferred_time_unit_type() -> None:
    invalid_time_unit_type: type[Nanoseconds] = cast(type[Nanoseconds], object())

    with pytest.raises(TypedTimeProviderInvalidInputTypeError):
        MonotonicClock(
            preferred_time_unit_type=invalid_time_unit_type,
            monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(1),
        )


def test_monotonic_clock_rejects_invalid_return_type() -> None:
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(1),
    )
    invalid_return_type: TimeUnitType = cast(TimeUnitType, object())

    with pytest.raises(TypedTimeProviderInvalidInputTypeError):
        monotonic_clock.now_monotonic(invalid_return_type)


def test_monotonic_clock_rejects_invalid_elapsed_return_type() -> None:
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(1),
    )
    invalid_return_type: TimeUnitType = cast(TimeUnitType, object())

    with pytest.raises(TypedTimeProviderInvalidInputTypeError):
        monotonic_clock.elapsed_since(
            Nanoseconds(0),
            invalid_return_type,
        )


def test_monotonic_clock_rejects_invalid_delta_time() -> None:
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_monotonic_nanosecond_factory(1),
    )
    invalid_delta_time: TimeUnitValue = cast(TimeUnitValue, object())

    with pytest.raises(TypedTimeProviderInvalidInputTypeError):
        monotonic_clock.now_monotonic_with_delta(invalid_delta_time)
