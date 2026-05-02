"""
Concrete typed UNIX timestamp formatter.

TimeFormatter is responsible only for converting typed UNIX timestamps to
human-readable timestamps. It does not read system time.
"""

from __future__ import annotations

from typing import Generic, Literal, TypeVar, overload

from typed_time_provider.conversion import (
    build_utc_datetime_from_unix_nanoseconds,
    convert_time_unit_to_nanoseconds,
    convert_utc_datetime_to_user_datetime,
)
from typed_time_provider.shared._helpers import format_datetime_with_precision
from typed_time_provider.shared.types import (
    BaseFormattedTimestamp,
    HourPrecisionFormattedTimestamp,
    MicrosecondPrecisionFormattedTimestamp,
    MillisecondPrecisionFormattedTimestamp,
    MinutePrecisionFormattedTimestamp,
    NanosecondPrecisionFormattedTimestamp,
    Nanoseconds,
    SecondPrecisionFormattedTimestamp,
    TimePrecision,
    TimeUnitValue,
)

DefaultFormattedTimestamp = TypeVar(
    "DefaultFormattedTimestamp",
    bound=BaseFormattedTimestamp,
    covariant=True,
)


class TimeFormatter(Generic[DefaultFormattedTimestamp]):
    """
    Concrete typed UNIX timestamp formatter.

    This formatter converts already captured UNIX timestamps into human-readable
    strings with explicit precision and timezone handling.

    Application services should usually depend on
    `TimeFormatterInterface[...]` and receive `TimeFormatter(...)` through
    dependency injection.
    """

    @overload
    def __new__(
        cls,
        default_time_precision: Literal[TimePrecision.HOUR],
    ) -> TimeFormatter[HourPrecisionFormattedTimestamp]: ...
    @overload
    def __new__(
        cls,
        default_time_precision: Literal[TimePrecision.MINUTE],
    ) -> TimeFormatter[MinutePrecisionFormattedTimestamp]: ...
    @overload
    def __new__(
        cls,
        default_time_precision: Literal[TimePrecision.SECOND],
    ) -> TimeFormatter[SecondPrecisionFormattedTimestamp]: ...
    @overload
    def __new__(
        cls,
        default_time_precision: Literal[TimePrecision.MILLISECOND],
    ) -> TimeFormatter[MillisecondPrecisionFormattedTimestamp]: ...
    @overload
    def __new__(
        cls,
        default_time_precision: Literal[TimePrecision.MICROSECOND],
    ) -> TimeFormatter[MicrosecondPrecisionFormattedTimestamp]: ...
    @overload
    def __new__(
        cls,
        default_time_precision: Literal[TimePrecision.NANOSECOND],
    ) -> TimeFormatter[NanosecondPrecisionFormattedTimestamp]: ...
    @overload
    def __new__(
        cls,
        default_time_precision: TimePrecision,
    ) -> TimeFormatter[BaseFormattedTimestamp]: ...
    def __new__(
        cls,
        default_time_precision: TimePrecision,
    ) -> TimeFormatter[BaseFormattedTimestamp]:
        return super().__new__(cls)

    def __init__(
        self,
        default_time_precision: TimePrecision,
    ) -> None:
        """
        Initialize formatter with default output precision.

        Args:
            default_time_precision: Formatting precision used when a method call
                does not provide an explicit return_precision.

        Notes:
            The precision value is stored without eager runtime validation. Use
            TypedTimeProviderRuntimeContractValidator.validate_time_formatter() when
            invalid provider wiring should fail fast during startup.
        """
        self._default_time_precision: TimePrecision = default_time_precision

    @overload
    def format_unix_to_human(
        self,
        unix_timestamp: TimeUnitValue,
        user_timezone_name: str | None,
        return_precision: None = None,
    ) -> DefaultFormattedTimestamp: ...
    @overload
    def format_unix_to_human(
        self,
        unix_timestamp: TimeUnitValue,
        user_timezone_name: str | None,
        return_precision: Literal[TimePrecision.HOUR],
    ) -> HourPrecisionFormattedTimestamp: ...
    @overload
    def format_unix_to_human(
        self,
        unix_timestamp: TimeUnitValue,
        user_timezone_name: str | None,
        return_precision: Literal[TimePrecision.MINUTE],
    ) -> MinutePrecisionFormattedTimestamp: ...
    @overload
    def format_unix_to_human(
        self,
        unix_timestamp: TimeUnitValue,
        user_timezone_name: str | None,
        return_precision: Literal[TimePrecision.SECOND],
    ) -> SecondPrecisionFormattedTimestamp: ...
    @overload
    def format_unix_to_human(
        self,
        unix_timestamp: TimeUnitValue,
        user_timezone_name: str | None,
        return_precision: Literal[TimePrecision.MILLISECOND],
    ) -> MillisecondPrecisionFormattedTimestamp: ...
    @overload
    def format_unix_to_human(
        self,
        unix_timestamp: TimeUnitValue,
        user_timezone_name: str | None,
        return_precision: Literal[TimePrecision.MICROSECOND],
    ) -> MicrosecondPrecisionFormattedTimestamp: ...
    @overload
    def format_unix_to_human(
        self,
        unix_timestamp: TimeUnitValue,
        user_timezone_name: str | None,
        return_precision: Literal[TimePrecision.NANOSECOND],
    ) -> NanosecondPrecisionFormattedTimestamp: ...
    @overload
    def format_unix_to_human(
        self,
        unix_timestamp: TimeUnitValue,
        user_timezone_name: str | None,
        return_precision: TimePrecision,
    ) -> BaseFormattedTimestamp: ...
    def format_unix_to_human(
        self,
        unix_timestamp: TimeUnitValue,
        user_timezone_name: str | None,
        return_precision: TimePrecision | None = None,
    ) -> BaseFormattedTimestamp:
        """
        Format a typed UNIX timestamp as a human-readable timestamp string.

        Args:
            unix_timestamp: UNIX timestamp expressed in one of the supported typed
                            time units
            user_timezone_name: IANA timezone name. When None, UTC is used.
                Invalid timezone names raise TypedTimeProviderInvalidInputValueError.
            return_precision: Desired output precision. When omitted, the
                formatter default precision is used.

        Returns:
            Typed formatted timestamp string matching the resolved precision.

        Raises:
            TypedTimeProviderInvalidInputTypeError:
                If unix_timestamp is not a supported typed time unit.
            TypedTimeProviderInvalidInputValueError:
                If user_timezone_name is not a valid IANA timezone name or if
                return_precision is not a supported TimePrecision value.
        """
        resolved_return_precision: TimePrecision = self._resolve_return_precision(
            return_precision=return_precision,
        )

        unix_nanoseconds: Nanoseconds = convert_time_unit_to_nanoseconds(
            time_unit_value=unix_timestamp,
        )

        utc_datetime, nanosecond_remainder = build_utc_datetime_from_unix_nanoseconds(
            unix_nanoseconds=unix_nanoseconds,
        )

        user_datetime, timezone_label = convert_utc_datetime_to_user_datetime(
            utc_datetime=utc_datetime,
            user_timezone_name=user_timezone_name,
        )

        return format_datetime_with_precision(
            user_datetime=user_datetime,
            nanosecond_remainder=nanosecond_remainder,
            timezone_label=timezone_label,
            return_precision=resolved_return_precision,
        )

    def _resolve_return_precision(
        self,
        return_precision: TimePrecision | None,
    ) -> TimePrecision:
        """
        Resolve an optional per-call formatting precision.

        Args:
            return_precision: Explicit timestamp precision requested by the
                caller, or `None`.

        Returns:
            The explicit precision when provided, otherwise the formatter default
            formatting precision.
        """
        if return_precision is None:
            return self._default_time_precision

        return return_precision

    @property
    def default_time_precision(self) -> TimePrecision:
        """
        Return the default timestamp precision used when return_precision is omitted.
        """
        return self._default_time_precision
