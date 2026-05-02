from __future__ import annotations

from collections.abc import Callable
from typing import cast

import typed_time_provider
import typed_time_provider.conversion
import typed_time_provider.monotonic_clock
import typed_time_provider.runtime_contract_validation
import typed_time_provider.shared
import typed_time_provider.time_formatter
import typed_time_provider.wall_clock
from typed_time_provider.monotonic_clock import MonotonicClockInterface
from typed_time_provider.shared.types import Nanoseconds
from typed_time_provider.time_formatter import TimeFormatterInterface
from typed_time_provider.wall_clock import WallClockInterface


def get_protocol_method(
    protocol_type: type[object],
    method_name: str,
) -> Callable[..., object]:
    method_candidate: object = vars(protocol_type)[method_name]

    return cast(Callable[..., object], method_candidate)


def test_root_package_exports_public_contract() -> None:
    exported_names: tuple[str, ...] = (
        "BaseFormattedTimestamp",
        "BaseTimeUnit",
        "DefaultTimeUnit",
        "HourPrecisionFormattedTimestamp",
        "Hours",
        "MicrosecondPrecisionFormattedTimestamp",
        "Microseconds",
        "MillisecondPrecisionFormattedTimestamp",
        "Milliseconds",
        "MinutePrecisionFormattedTimestamp",
        "Minutes",
        "MonotonicClock",
        "MonotonicClockInterface",
        "NanosecondPrecisionFormattedTimestamp",
        "Nanoseconds",
        "SecondPrecisionFormattedTimestamp",
        "Seconds",
        "SUPPORTED_TIME_UNIT_TYPES",
        "SupportedTimeUnitTypes",
        "TimeFormatter",
        "TimeFormatterInterface",
        "TimePrecision",
        "TypedTimeProviderError",
        "TypedTimeProviderInvalidInputTypeError",
        "TypedTimeProviderInvalidInputValueError",
        "TypedTimeProviderInvariantViolationError",
        "TypedTimeProviderRuntimeContractValidator",
        "TimeUnitType",
        "TimeUnitValue",
        "WallClock",
        "WallClockInterface",
    )

    for exported_name in exported_names:
        assert hasattr(typed_time_provider, exported_name)


def test_subpackages_export_expected_public_names() -> None:
    assert "convert_time_unit_to_nanoseconds" in typed_time_provider.conversion.__all__
    assert "convert_nanoseconds_to_time_unit" in typed_time_provider.conversion.__all__
    assert "WallClock" in typed_time_provider.wall_clock.__all__
    assert "WallClockInterface" in typed_time_provider.wall_clock.__all__
    assert "MonotonicClock" in typed_time_provider.monotonic_clock.__all__
    assert "MonotonicClockInterface" in typed_time_provider.monotonic_clock.__all__
    assert "TimeFormatter" in typed_time_provider.time_formatter.__all__
    assert "TimeFormatterInterface" in typed_time_provider.time_formatter.__all__
    assert (
        "TypedTimeProviderRuntimeContractValidator"
        in typed_time_provider.runtime_contract_validation.__all__
    )
    assert "Nanoseconds" in typed_time_provider.shared.__all__


def test_protocol_method_bodies_are_noop_contracts() -> None:
    wall_clock_now_method: Callable[..., object] = get_protocol_method(
        WallClockInterface,
        "now_unix",
    )
    wall_clock_delta_method: Callable[..., object] = get_protocol_method(
        WallClockInterface,
        "now_unix_with_delta",
    )
    monotonic_clock_now_method: Callable[..., object] = get_protocol_method(
        MonotonicClockInterface,
        "now_monotonic",
    )
    monotonic_clock_delta_method: Callable[..., object] = get_protocol_method(
        MonotonicClockInterface,
        "now_monotonic_with_delta",
    )
    monotonic_clock_elapsed_method: Callable[..., object] = get_protocol_method(
        MonotonicClockInterface,
        "elapsed_since",
    )
    monotonic_clock_has_elapsed_method: Callable[..., object] = get_protocol_method(
        MonotonicClockInterface,
        "has_elapsed_since",
    )
    monotonic_clock_deadline_method: Callable[..., object] = get_protocol_method(
        MonotonicClockInterface,
        "is_deadline_reached",
    )
    time_formatter_method: Callable[..., object] = get_protocol_method(
        TimeFormatterInterface,
        "format_unix_to_human",
    )

    wall_clock_now_value: object = wall_clock_now_method(object())
    wall_clock_delta_value: object = wall_clock_delta_method(
        object(),
        Nanoseconds(1),
    )

    monotonic_clock_now_value: object = monotonic_clock_now_method(object())
    monotonic_clock_delta_value: object = monotonic_clock_delta_method(
        object(),
        Nanoseconds(1),
    )
    monotonic_clock_elapsed_value: object = monotonic_clock_elapsed_method(
        object(),
        Nanoseconds(1),
    )
    monotonic_clock_has_elapsed_value: object = monotonic_clock_has_elapsed_method(
        object(),
        Nanoseconds(1),
        Nanoseconds(1),
    )
    monotonic_clock_deadline_value: object = monotonic_clock_deadline_method(
        object(),
        Nanoseconds(1),
    )

    formatted_timestamp_value: object = time_formatter_method(
        object(),
        Nanoseconds(1),
        None,
    )

    assert wall_clock_now_value is None
    assert wall_clock_delta_value is None
    assert monotonic_clock_now_value is None
    assert monotonic_clock_delta_value is None
    assert monotonic_clock_elapsed_value is None
    assert monotonic_clock_has_elapsed_value is None
    assert monotonic_clock_deadline_value is None
    assert formatted_timestamp_value is None
