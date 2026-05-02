from __future__ import annotations

from typed_time_provider import (
    Microseconds,
    Milliseconds,
    Nanoseconds,
    Seconds,
    WallClock,
)

FIXED_UNIX_NANOSECONDS: int = 1_775_000_000_123_456_789


def fixed_unix_nanosecond_factory() -> int:
    return FIXED_UNIX_NANOSECONDS


def main() -> None:
    wall_clock: WallClock[Microseconds] = WallClock(
        preferred_time_unit_type=Microseconds,
        unix_nanosecond_factory=fixed_unix_nanosecond_factory,
    )

    current_unix_microseconds: Microseconds = wall_clock.now_unix()
    current_unix_seconds: Seconds = wall_clock.now_unix(return_type=Seconds)
    current_unix_nanoseconds: Nanoseconds = wall_clock.now_unix(return_type=Nanoseconds)

    shifted_unix_milliseconds: Milliseconds = wall_clock.now_unix_with_delta(
        delta_time=Seconds(30),
        return_type=Milliseconds,
    )

    print("Current UNIX microseconds:", current_unix_microseconds)
    print("Current UNIX seconds:", current_unix_seconds)
    print("Current UNIX nanoseconds:", current_unix_nanoseconds)
    print("UNIX milliseconds after 30 seconds:", shifted_unix_milliseconds)


if __name__ == "__main__":
    main()
