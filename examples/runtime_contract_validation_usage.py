from __future__ import annotations

from typing import cast

from typed_time_provider import (
    Microseconds,
    SecondPrecisionFormattedTimestamp,
    TimeFormatter,
    TimePrecision,
    TypedTimeProviderInvalidInputTypeError,
    TypedTimeProviderRuntimeContractValidator,
    WallClock,
)


def trusted_unix_nanosecond_factory() -> int:
    return 1_775_000_000_123_456_789


def untrusted_unix_nanosecond_factory() -> int:
    untrusted_value: object = "not-an-int"

    return cast(int, untrusted_value)


def main() -> None:
    runtime_contract_validator: TypedTimeProviderRuntimeContractValidator
    runtime_contract_validator = TypedTimeProviderRuntimeContractValidator()

    valid_wall_clock: WallClock[Microseconds] = WallClock(
        preferred_time_unit_type=Microseconds,
        unix_nanosecond_factory=trusted_unix_nanosecond_factory,
    )

    valid_time_formatter: TimeFormatter[SecondPrecisionFormattedTimestamp]
    valid_time_formatter = TimeFormatter(
        default_time_precision=TimePrecision.SECOND,
    )

    runtime_contract_validator.validate_wall_clock(wall_clock=valid_wall_clock)
    runtime_contract_validator.validate_time_formatter(
        time_formatter=valid_time_formatter,
    )

    invalid_wall_clock: WallClock[Microseconds] = WallClock(
        preferred_time_unit_type=Microseconds,
        unix_nanosecond_factory=untrusted_unix_nanosecond_factory,
    )

    try:
        runtime_contract_validator.validate_wall_clock(
            wall_clock=invalid_wall_clock,
        )
    except TypedTimeProviderInvalidInputTypeError as exception:
        print("Invalid wall-clock configuration detected:", exception)


if __name__ == "__main__":
    main()
