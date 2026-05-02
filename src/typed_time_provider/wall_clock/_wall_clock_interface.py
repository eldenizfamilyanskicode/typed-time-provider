"""Protocol interface for dependency-injected wall-clock providers."""

from __future__ import annotations

from typing import Protocol, overload

from typed_time_provider.shared.types import (
    DefaultTimeUnit,
    RequestedHours,
    RequestedMicroseconds,
    RequestedMilliseconds,
    RequestedMinutes,
    RequestedNanoseconds,
    RequestedSeconds,
    TimeUnitType,
    TimeUnitValue,
)


class WallClockInterface(Protocol[DefaultTimeUnit]):
    """
    Structural protocol for dependency-injected wall-clock providers.

    The protocol describes wall-clock UNIX timestamp operations without forcing
    implementations to inherit from an abstract base class.
    """

    @overload
    def now_unix(self, return_type: type[RequestedHours]) -> RequestedHours: ...

    @overload
    def now_unix(self, return_type: type[RequestedMinutes]) -> RequestedMinutes: ...

    @overload
    def now_unix(self, return_type: type[RequestedSeconds]) -> RequestedSeconds: ...

    @overload
    def now_unix(
        self,
        return_type: type[RequestedMilliseconds],
    ) -> RequestedMilliseconds: ...

    @overload
    def now_unix(
        self,
        return_type: type[RequestedMicroseconds],
    ) -> RequestedMicroseconds: ...

    @overload
    def now_unix(
        self,
        return_type: type[RequestedNanoseconds],
    ) -> RequestedNanoseconds: ...

    @overload
    def now_unix(self, return_type: None = None) -> DefaultTimeUnit: ...

    def now_unix(
        self,
        return_type: TimeUnitType | None = None,
    ) -> TimeUnitValue:
        """
        Return the current wall-clock UNIX timestamp.
        """
        ...

    @overload
    def now_unix_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: type[RequestedHours],
    ) -> RequestedHours: ...

    @overload
    def now_unix_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: type[RequestedMinutes],
    ) -> RequestedMinutes: ...

    @overload
    def now_unix_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: type[RequestedSeconds],
    ) -> RequestedSeconds: ...

    @overload
    def now_unix_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: type[RequestedMilliseconds],
    ) -> RequestedMilliseconds: ...

    @overload
    def now_unix_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: type[RequestedMicroseconds],
    ) -> RequestedMicroseconds: ...

    @overload
    def now_unix_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: type[RequestedNanoseconds],
    ) -> RequestedNanoseconds: ...

    @overload
    def now_unix_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: None = None,
    ) -> DefaultTimeUnit: ...

    def now_unix_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: TimeUnitType | None = None,
    ) -> TimeUnitValue:
        """
        Return the current wall-clock UNIX timestamp shifted by a typed delta.
        """
        ...
