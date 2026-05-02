"""Protocol interface for dependency-injected monotonic clock providers."""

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


class MonotonicClockInterface(Protocol[DefaultTimeUnit]):
    """
    Structural protocol for dependency-injected monotonic clocks.

    The protocol describes monotonic timer operations without forcing
    implementations to inherit from an abstract base class. A clock exposes a
    default timer unit while still allowing callers to request a different return
    unit per method call.
    """

    @overload
    def now_monotonic(self, return_type: type[RequestedHours]) -> RequestedHours: ...

    @overload
    def now_monotonic(
        self, return_type: type[RequestedMinutes]
    ) -> RequestedMinutes: ...

    @overload
    def now_monotonic(
        self, return_type: type[RequestedSeconds]
    ) -> RequestedSeconds: ...

    @overload
    def now_monotonic(
        self,
        return_type: type[RequestedMilliseconds],
    ) -> RequestedMilliseconds: ...

    @overload
    def now_monotonic(
        self,
        return_type: type[RequestedMicroseconds],
    ) -> RequestedMicroseconds: ...

    @overload
    def now_monotonic(
        self,
        return_type: type[RequestedNanoseconds],
    ) -> RequestedNanoseconds: ...

    @overload
    def now_monotonic(self, return_type: None = None) -> DefaultTimeUnit: ...

    def now_monotonic(
        self,
        return_type: TimeUnitType | None = None,
    ) -> TimeUnitValue:
        """
        Return the current monotonic timer value.

        Args:
            return_type: Optional explicit timer unit. When omitted, the
                implementation returns the value in its default unit.

        Returns:
            Current monotonic timer value in the requested or default typed unit.
        """
        ...

    @overload
    def now_monotonic_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: type[RequestedHours],
    ) -> RequestedHours: ...

    @overload
    def now_monotonic_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: type[RequestedMinutes],
    ) -> RequestedMinutes: ...

    @overload
    def now_monotonic_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: type[RequestedSeconds],
    ) -> RequestedSeconds: ...

    @overload
    def now_monotonic_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: type[RequestedMilliseconds],
    ) -> RequestedMilliseconds: ...

    @overload
    def now_monotonic_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: type[RequestedMicroseconds],
    ) -> RequestedMicroseconds: ...

    @overload
    def now_monotonic_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: type[RequestedNanoseconds],
    ) -> RequestedNanoseconds: ...

    @overload
    def now_monotonic_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: None = None,
    ) -> DefaultTimeUnit: ...

    def now_monotonic_with_delta(
        self,
        delta_time: TimeUnitValue,
        return_type: TimeUnitType | None = None,
    ) -> TimeUnitValue:
        """
        Return the current monotonic timer value shifted by a typed delta.

        Args:
            delta_time: Duration value to add to the current monotonic timer value.
            return_type: Optional explicit timer unit. When omitted, the
                implementation returns the value in its default unit.

        Returns:
            Shifted monotonic timer value in the requested or default typed unit.
        """
        ...

    @overload
    def elapsed_since(
        self,
        started_at: TimeUnitValue,
        return_type: type[RequestedHours],
    ) -> RequestedHours: ...

    @overload
    def elapsed_since(
        self,
        started_at: TimeUnitValue,
        return_type: type[RequestedMinutes],
    ) -> RequestedMinutes: ...

    @overload
    def elapsed_since(
        self,
        started_at: TimeUnitValue,
        return_type: type[RequestedSeconds],
    ) -> RequestedSeconds: ...

    @overload
    def elapsed_since(
        self,
        started_at: TimeUnitValue,
        return_type: type[RequestedMilliseconds],
    ) -> RequestedMilliseconds: ...

    @overload
    def elapsed_since(
        self,
        started_at: TimeUnitValue,
        return_type: type[RequestedMicroseconds],
    ) -> RequestedMicroseconds: ...

    @overload
    def elapsed_since(
        self,
        started_at: TimeUnitValue,
        return_type: type[RequestedNanoseconds],
    ) -> RequestedNanoseconds: ...

    @overload
    def elapsed_since(
        self,
        started_at: TimeUnitValue,
        return_type: None = None,
    ) -> DefaultTimeUnit: ...

    def elapsed_since(
        self,
        started_at: TimeUnitValue,
        return_type: TimeUnitType | None = None,
    ) -> TimeUnitValue:
        """
        Return elapsed monotonic duration since a previously captured monotonic value.
        """
        ...

    def has_elapsed_since(
        self,
        started_at: TimeUnitValue,
        elapsed_time: TimeUnitValue,
    ) -> bool:
        """
        Return whether elapsed_time has elapsed since started_at.
        """
        ...

    def is_deadline_reached(
        self,
        deadline_time: TimeUnitValue,
    ) -> bool:
        """
        Return whether a monotonic deadline has been reached.
        """
        ...
