from __future__ import annotations

from datetime import datetime, timezone
from typing import cast

import pytest

from typed_time_provider.conversion import (
    build_utc_datetime_from_unix_nanoseconds,
    convert_utc_datetime_to_user_datetime,
)
from typed_time_provider.shared._exceptions import (
    TypedTimeProviderInvalidInputTypeError,
    TypedTimeProviderInvalidInputValueError,
)
from typed_time_provider.shared.types import (
    BaseFormattedTimestamp,
    HourPrecisionFormattedTimestamp,
    MicrosecondPrecisionFormattedTimestamp,
    MillisecondPrecisionFormattedTimestamp,
    MinutePrecisionFormattedTimestamp,
    NanosecondPrecisionFormattedTimestamp,
    Nanoseconds,
    SecondPrecisionFormattedTimestamp,
    Seconds,
    TimePrecision,
    TimeUnitValue,
)
from typed_time_provider.time_formatter import TimeFormatter


def test_build_utc_datetime_from_unix_nanoseconds_preserves_remainder() -> None:
    unix_nanoseconds: Nanoseconds = Nanoseconds(1_234_567_890)

    utc_datetime, nanosecond_remainder = build_utc_datetime_from_unix_nanoseconds(
        unix_nanoseconds,
    )

    assert utc_datetime == datetime(
        1970,
        1,
        1,
        0,
        0,
        1,
        234567,
        tzinfo=timezone.utc,
    )
    assert nanosecond_remainder == Nanoseconds(234_567_890)


def test_convert_utc_datetime_to_user_datetime_uses_utc_when_timezone_is_none() -> None:
    utc_datetime: datetime = datetime(
        2026,
        1,
        1,
        12,
        30,
        0,
        tzinfo=timezone.utc,
    )

    user_datetime, timezone_label = convert_utc_datetime_to_user_datetime(
        utc_datetime,
        None,
    )

    assert user_datetime is utc_datetime
    assert timezone_label == "UTC"


def test_convert_utc_datetime_to_user_datetime_uses_requested_timezone() -> None:
    utc_datetime: datetime = datetime(
        2026,
        1,
        1,
        12,
        30,
        0,
        tzinfo=timezone.utc,
    )

    user_datetime, timezone_label = convert_utc_datetime_to_user_datetime(
        utc_datetime,
        "Europe/Berlin",
    )

    assert user_datetime.hour == 13
    assert user_datetime.tzinfo is not None
    assert timezone_label == "Europe/Berlin"


def test_convert_utc_datetime_to_user_datetime_rejects_invalid_timezone() -> None:
    utc_datetime: datetime = datetime(
        2026,
        1,
        1,
        12,
        30,
        0,
        tzinfo=timezone.utc,
    )

    with pytest.raises(
        TypedTimeProviderInvalidInputValueError, match="Invalid timezone"
    ):
        convert_utc_datetime_to_user_datetime(
            utc_datetime,
            "Invalid/Timezone",
        )


def test_time_formatter_formats_default_nanosecond_precision() -> None:
    time_formatter: TimeFormatter[BaseFormattedTimestamp] = TimeFormatter(
        TimePrecision.NANOSECOND,
    )

    formatted_timestamp: BaseFormattedTimestamp = time_formatter.format_unix_to_human(
        Nanoseconds(1_234_567_890),
        None,
    )

    assert type(formatted_timestamp) is NanosecondPrecisionFormattedTimestamp
    assert formatted_timestamp == "1970-01-01 00:00:01.234567890 UTC"
    assert time_formatter.default_time_precision is TimePrecision.NANOSECOND


def test_time_formatter_formats_every_explicit_precision() -> None:
    time_formatter: TimeFormatter[BaseFormattedTimestamp] = TimeFormatter(
        TimePrecision.NANOSECOND,
    )
    unix_timestamp: Nanoseconds = Nanoseconds(1_234_567_890)

    hour_timestamp: HourPrecisionFormattedTimestamp = (
        time_formatter.format_unix_to_human(
            unix_timestamp,
            None,
            TimePrecision.HOUR,
        )
    )
    minute_timestamp: MinutePrecisionFormattedTimestamp = (
        time_formatter.format_unix_to_human(
            unix_timestamp,
            None,
            TimePrecision.MINUTE,
        )
    )
    second_timestamp: SecondPrecisionFormattedTimestamp = (
        time_formatter.format_unix_to_human(
            unix_timestamp,
            None,
            TimePrecision.SECOND,
        )
    )
    millisecond_timestamp: MillisecondPrecisionFormattedTimestamp = (
        time_formatter.format_unix_to_human(
            unix_timestamp,
            None,
            TimePrecision.MILLISECOND,
        )
    )
    microsecond_timestamp: MicrosecondPrecisionFormattedTimestamp = (
        time_formatter.format_unix_to_human(
            unix_timestamp,
            None,
            TimePrecision.MICROSECOND,
        )
    )
    nanosecond_timestamp: NanosecondPrecisionFormattedTimestamp = (
        time_formatter.format_unix_to_human(
            unix_timestamp,
            None,
            TimePrecision.NANOSECOND,
        )
    )

    assert type(hour_timestamp) is HourPrecisionFormattedTimestamp
    assert hour_timestamp == "1970-01-01 00 UTC"
    assert type(minute_timestamp) is MinutePrecisionFormattedTimestamp
    assert minute_timestamp == "1970-01-01 00:00 UTC"
    assert type(second_timestamp) is SecondPrecisionFormattedTimestamp
    assert second_timestamp == "1970-01-01 00:00:01 UTC"
    assert type(millisecond_timestamp) is MillisecondPrecisionFormattedTimestamp
    assert millisecond_timestamp == "1970-01-01 00:00:01.234 UTC"
    assert type(microsecond_timestamp) is MicrosecondPrecisionFormattedTimestamp
    assert microsecond_timestamp == "1970-01-01 00:00:01.234567 UTC"
    assert type(nanosecond_timestamp) is NanosecondPrecisionFormattedTimestamp
    assert nanosecond_timestamp == "1970-01-01 00:00:01.234567890 UTC"


def test_time_formatter_accepts_non_nanosecond_unix_timestamp_units() -> None:
    time_formatter: TimeFormatter[BaseFormattedTimestamp] = TimeFormatter(
        TimePrecision.SECOND,
    )

    formatted_timestamp: SecondPrecisionFormattedTimestamp = (
        time_formatter.format_unix_to_human(
            Seconds(1),
            None,
            TimePrecision.SECOND,
        )
    )

    assert formatted_timestamp == "1970-01-01 00:00:01 UTC"


def test_time_formatter_formats_requested_timezone() -> None:
    time_formatter: TimeFormatter[BaseFormattedTimestamp] = TimeFormatter(
        TimePrecision.MINUTE,
    )

    formatted_timestamp: MinutePrecisionFormattedTimestamp = (
        time_formatter.format_unix_to_human(
            Nanoseconds(0),
            "Europe/Berlin",
            TimePrecision.MINUTE,
        )
    )

    assert formatted_timestamp == "1970-01-01 01:00 Europe/Berlin"


def test_time_formatter_rejects_invalid_unix_timestamp_value() -> None:
    time_formatter: TimeFormatter[BaseFormattedTimestamp] = TimeFormatter(
        TimePrecision.SECOND,
    )
    invalid_unix_timestamp: TimeUnitValue = cast(TimeUnitValue, object())

    with pytest.raises(TypedTimeProviderInvalidInputTypeError):
        time_formatter.format_unix_to_human(
            invalid_unix_timestamp,
            None,
        )


def test_time_formatter_rejects_invalid_timezone() -> None:
    time_formatter: TimeFormatter[BaseFormattedTimestamp] = TimeFormatter(
        TimePrecision.SECOND,
    )

    with pytest.raises(
        TypedTimeProviderInvalidInputValueError, match="Invalid timezone"
    ):
        time_formatter.format_unix_to_human(
            Nanoseconds(0),
            "Invalid/Timezone",
        )


def test_time_formatter_rejects_invalid_return_precision() -> None:
    time_formatter: TimeFormatter[BaseFormattedTimestamp] = TimeFormatter(
        TimePrecision.SECOND,
    )
    invalid_time_precision: TimePrecision = cast(TimePrecision, "unsupported")

    with pytest.raises(TypedTimeProviderInvalidInputValueError, match="Unsupported"):
        time_formatter.format_unix_to_human(
            Nanoseconds(0),
            None,
            invalid_time_precision,
        )
