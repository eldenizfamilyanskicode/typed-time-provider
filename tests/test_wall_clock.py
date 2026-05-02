from __future__ import annotations

from collections.abc import Callable
from typing import cast

import pytest

from typed_time_provider.shared._exceptions import (
    TypedTimeProviderInvalidInputTypeError,
)
from typed_time_provider.shared.types import (
    Microseconds,
    Milliseconds,
    Nanoseconds,
    Seconds,
    TimeUnitType,
    TimeUnitValue,
)
from typed_time_provider.wall_clock import WallClock


class SemanticMicroseconds(Microseconds):
    pass


def build_unix_nanosecond_factory(
    produced_nanoseconds: int,
) -> Callable[[], int]:
    def unix_nanosecond_factory() -> int:
        return produced_nanoseconds

    return unix_nanosecond_factory


def test_wall_clock_returns_default_and_requested_units() -> None:
    unix_nanosecond_factory: Callable[[], int] = build_unix_nanosecond_factory(
        1_234_567_890,
    )
    wall_clock: WallClock[Nanoseconds] = WallClock(
        preferred_time_unit_type=Nanoseconds,
        unix_nanosecond_factory=unix_nanosecond_factory,
    )

    default_timestamp: Nanoseconds = wall_clock.now_unix()
    explicit_microseconds_timestamp: Microseconds = wall_clock.now_unix(
        Microseconds,
    )

    assert default_timestamp == Nanoseconds(1_234_567_890)
    assert explicit_microseconds_timestamp == Microseconds(1_234_567)
    assert wall_clock.preferred_time_unit_type is Nanoseconds
    assert wall_clock.unix_nanosecond_factory is unix_nanosecond_factory


def test_wall_clock_preserves_semantic_default_unit_subclass() -> None:
    wall_clock: WallClock[SemanticMicroseconds] = WallClock(
        preferred_time_unit_type=SemanticMicroseconds,
        unix_nanosecond_factory=build_unix_nanosecond_factory(2_500),
    )

    default_timestamp: SemanticMicroseconds = wall_clock.now_unix()

    assert type(default_timestamp) is SemanticMicroseconds
    assert default_timestamp == SemanticMicroseconds(2)


def test_wall_clock_returns_shifted_unix_time_with_delta() -> None:
    wall_clock: WallClock[Nanoseconds] = WallClock(
        preferred_time_unit_type=Nanoseconds,
        unix_nanosecond_factory=build_unix_nanosecond_factory(1_000_000_000),
    )

    default_shifted_timestamp: Nanoseconds = wall_clock.now_unix_with_delta(
        Milliseconds(2),
    )
    explicit_shifted_timestamp: Milliseconds = wall_clock.now_unix_with_delta(
        Milliseconds(2),
        Milliseconds,
    )

    assert default_shifted_timestamp == Nanoseconds(1_002_000_000)
    assert explicit_shifted_timestamp == Milliseconds(1_002)


def test_wall_clock_accepts_negative_delta() -> None:
    wall_clock: WallClock[Seconds] = WallClock(
        preferred_time_unit_type=Seconds,
        unix_nanosecond_factory=build_unix_nanosecond_factory(2_000_000_000),
    )

    shifted_timestamp: Seconds = wall_clock.now_unix_with_delta(
        Seconds(-1),
    )

    assert shifted_timestamp == Seconds(1)


def test_wall_clock_rejects_invalid_preferred_time_unit_type() -> None:
    invalid_time_unit_type: type[Nanoseconds] = cast(type[Nanoseconds], object())

    with pytest.raises(TypedTimeProviderInvalidInputTypeError):
        WallClock(
            preferred_time_unit_type=invalid_time_unit_type,
            unix_nanosecond_factory=build_unix_nanosecond_factory(1),
        )


def test_wall_clock_rejects_invalid_return_type() -> None:
    wall_clock: WallClock[Nanoseconds] = WallClock(
        preferred_time_unit_type=Nanoseconds,
        unix_nanosecond_factory=build_unix_nanosecond_factory(1),
    )
    invalid_return_type: TimeUnitType = cast(TimeUnitType, object())

    with pytest.raises(TypedTimeProviderInvalidInputTypeError):
        wall_clock.now_unix(invalid_return_type)


def test_wall_clock_rejects_invalid_delta_time() -> None:
    wall_clock: WallClock[Nanoseconds] = WallClock(
        preferred_time_unit_type=Nanoseconds,
        unix_nanosecond_factory=build_unix_nanosecond_factory(1),
    )
    invalid_delta_time: TimeUnitValue = cast(TimeUnitValue, object())

    with pytest.raises(TypedTimeProviderInvalidInputTypeError):
        wall_clock.now_unix_with_delta(invalid_delta_time)
