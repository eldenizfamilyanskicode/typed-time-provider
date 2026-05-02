from __future__ import annotations

from collections.abc import Callable
from typing import cast

import pytest

from typed_time_provider.monotonic_clock import MonotonicClock
from typed_time_provider.runtime_contract_validation import (
    TypedTimeProviderRuntimeContractValidator,
)
from typed_time_provider.shared._exceptions import (
    TypedTimeProviderInvalidInputTypeError,
    TypedTimeProviderInvalidInputValueError,
)
from typed_time_provider.shared.types import (
    BaseFormattedTimestamp,
    Nanoseconds,
    TimePrecision,
)
from typed_time_provider.time_formatter import TimeFormatter
from typed_time_provider.wall_clock import WallClock


def build_valid_nanosecond_factory() -> int:
    return 1


def build_invalid_nanosecond_factory_result() -> int:
    return cast(int, "not-an-int")


def test_runtime_contract_validator_accepts_valid_providers() -> None:
    validator: TypedTimeProviderRuntimeContractValidator = (
        TypedTimeProviderRuntimeContractValidator()
    )
    wall_clock: WallClock[Nanoseconds] = WallClock(
        preferred_time_unit_type=Nanoseconds,
        unix_nanosecond_factory=build_valid_nanosecond_factory,
    )
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_valid_nanosecond_factory,
    )
    time_formatter: TimeFormatter[BaseFormattedTimestamp] = TimeFormatter(
        TimePrecision.SECOND,
    )

    validator.validate_wall_clock(wall_clock)
    validator.validate_monotonic_clock(monotonic_clock)
    validator.validate_time_formatter(time_formatter)


def test_runtime_contract_validator_rejects_non_callable_wall_clock_factory() -> None:
    validator: TypedTimeProviderRuntimeContractValidator = (
        TypedTimeProviderRuntimeContractValidator()
    )
    non_callable_factory: Callable[[], int] = cast(Callable[[], int], object())
    wall_clock: WallClock[Nanoseconds] = WallClock(
        preferred_time_unit_type=Nanoseconds,
        unix_nanosecond_factory=non_callable_factory,
    )

    with pytest.raises(
        TypedTimeProviderInvalidInputTypeError, match="Expected callable"
    ):
        validator.validate_wall_clock(wall_clock)


def test_runtime_contract_validator_rejects_non_int_monotonic_factory_result() -> None:
    validator: TypedTimeProviderRuntimeContractValidator = (
        TypedTimeProviderRuntimeContractValidator()
    )
    monotonic_clock: MonotonicClock[Nanoseconds] = MonotonicClock(
        preferred_time_unit_type=Nanoseconds,
        monotonic_nanosecond_factory=build_invalid_nanosecond_factory_result,
    )

    with pytest.raises(TypedTimeProviderInvalidInputTypeError, match="Expected int"):
        validator.validate_monotonic_clock(monotonic_clock)


def test_runtime_contract_validator_rejects_invalid_formatter_precision() -> None:
    validator: TypedTimeProviderRuntimeContractValidator = (
        TypedTimeProviderRuntimeContractValidator()
    )
    invalid_time_precision: TimePrecision = cast(TimePrecision, "unsupported")
    time_formatter: TimeFormatter[BaseFormattedTimestamp] = TimeFormatter(
        invalid_time_precision,
    )

    with pytest.raises(TypedTimeProviderInvalidInputValueError):
        validator.validate_time_formatter(time_formatter)
