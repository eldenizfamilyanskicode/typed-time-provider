"""Protocol interface for dependency-injected time formatters."""

from __future__ import annotations

from typing import Literal, Protocol, TypeVar, overload

from typed_time_provider.shared.types import (
    BaseFormattedTimestamp,
    HourPrecisionFormattedTimestamp,
    MicrosecondPrecisionFormattedTimestamp,
    MillisecondPrecisionFormattedTimestamp,
    MinutePrecisionFormattedTimestamp,
    NanosecondPrecisionFormattedTimestamp,
    SecondPrecisionFormattedTimestamp,
    TimePrecision,
    TimeUnitValue,
)

DefaultFormattedTimestamp = TypeVar(
    "DefaultFormattedTimestamp",
    bound=BaseFormattedTimestamp,
    covariant=True,
)


class TimeFormatterInterface(Protocol[DefaultFormattedTimestamp]):
    """
    Structural protocol for dependency-injected time formatters.

    The protocol describes formatting operations without forcing implementations
    to inherit from an abstract base class.
    """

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
            unix_timestamp: UNIX timestamp expressed in one of the supported
                typed time units.
            user_timezone_name: IANA timezone name. Implementations should use
                UTC when the value is None and should reject invalid timezone
                names explicitly.
            return_precision: Desired output precision. When omitted, the
                implementation returns the timestamp using its default precision.

        Returns:
            Typed formatted timestamp string matching the resolved precision.
        """
        ...
