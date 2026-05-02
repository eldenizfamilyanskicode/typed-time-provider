from __future__ import annotations

from typed_time_provider import (
    Microseconds,
    NanosecondPrecisionFormattedTimestamp,
    Nanoseconds,
    SecondPrecisionFormattedTimestamp,
    Seconds,
    TimeFormatter,
    TimePrecision,
)

FIXED_UNIX_NANOSECONDS: int = 1_775_000_000_123_456_789


def main() -> None:
    nanosecond_formatter: TimeFormatter[NanosecondPrecisionFormattedTimestamp]
    nanosecond_formatter = TimeFormatter(
        default_time_precision=TimePrecision.NANOSECOND,
    )

    second_formatter: TimeFormatter[SecondPrecisionFormattedTimestamp]
    second_formatter = TimeFormatter(
        default_time_precision=TimePrecision.SECOND,
    )

    berlin_timestamp: NanosecondPrecisionFormattedTimestamp
    berlin_timestamp = nanosecond_formatter.format_unix_to_human(
        unix_timestamp=Nanoseconds(FIXED_UNIX_NANOSECONDS),
        user_timezone_name="Europe/Berlin",
    )

    utc_timestamp: SecondPrecisionFormattedTimestamp
    utc_timestamp = second_formatter.format_unix_to_human(
        unix_timestamp=Seconds(1_775_000_000),
        user_timezone_name=None,
    )

    explicit_precision_timestamp = nanosecond_formatter.format_unix_to_human(
        unix_timestamp=Microseconds(1_775_000_000_123_456),
        user_timezone_name="Asia/Baku",
        return_precision=TimePrecision.MICROSECOND,
    )

    print("Berlin timestamp:", berlin_timestamp)
    print("UTC timestamp:", utc_timestamp)
    print("Explicit microsecond precision timestamp:", explicit_precision_timestamp)


if __name__ == "__main__":
    main()
