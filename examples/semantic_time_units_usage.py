from __future__ import annotations

from examples._deterministic_nanosecond_factory import (
    DeterministicNanosecondFactory,
)
from typed_time_provider import (
    MicrosecondPrecisionFormattedTimestamp,
    Microseconds,
    Milliseconds,
    MonotonicClock,
    Nanoseconds,
    TimeFormatter,
    TimePrecision,
    WallClock,
)


class UnixTimestampMicroseconds(Microseconds):
    """UNIX timestamp stored with microsecond precision."""


class MonotonicDeadlineMilliseconds(Milliseconds):
    """Monotonic deadline stored with millisecond precision."""


class DurationMilliseconds(Milliseconds):
    """Duration stored with millisecond precision."""


def fixed_unix_nanosecond_factory() -> int:
    return 1_775_000_000_123_456_789


def main() -> None:
    wall_clock: WallClock[UnixTimestampMicroseconds] = WallClock(
        preferred_time_unit_type=UnixTimestampMicroseconds,
        unix_nanosecond_factory=fixed_unix_nanosecond_factory,
    )

    unix_timestamp_microseconds: UnixTimestampMicroseconds = wall_clock.now_unix()

    unix_timestamp_nanoseconds: Nanoseconds = wall_clock.now_unix(
        return_type=Nanoseconds,
    )

    time_formatter: TimeFormatter[MicrosecondPrecisionFormattedTimestamp]
    time_formatter = TimeFormatter(
        default_time_precision=TimePrecision.MICROSECOND,
    )

    human_timestamp: MicrosecondPrecisionFormattedTimestamp
    human_timestamp = time_formatter.format_unix_to_human(
        unix_timestamp=unix_timestamp_microseconds,
        user_timezone_name="UTC",
    )

    monotonic_nanosecond_factory: DeterministicNanosecondFactory
    monotonic_nanosecond_factory = DeterministicNanosecondFactory(
        initial_nanoseconds=5_000_000_000,
        step_nanoseconds=100_000_000,
    )

    monotonic_clock: MonotonicClock[MonotonicDeadlineMilliseconds]
    monotonic_clock = MonotonicClock(
        preferred_time_unit_type=MonotonicDeadlineMilliseconds,
        monotonic_nanosecond_factory=(monotonic_nanosecond_factory.produce_nanoseconds),
    )

    deadline_milliseconds: MonotonicDeadlineMilliseconds
    deadline_milliseconds = monotonic_clock.now_monotonic_with_delta(
        delta_time=DurationMilliseconds(500),
    )

    is_deadline_reached: bool = monotonic_clock.is_deadline_reached(
        deadline_time=deadline_milliseconds,
    )

    print("UNIX timestamp microseconds:", unix_timestamp_microseconds)
    print("UNIX timestamp nanoseconds:", unix_timestamp_nanoseconds)
    print("Human timestamp:", human_timestamp)
    print("Monotonic deadline milliseconds:", deadline_milliseconds)
    print("Is deadline reached:", is_deadline_reached)


if __name__ == "__main__":
    main()
