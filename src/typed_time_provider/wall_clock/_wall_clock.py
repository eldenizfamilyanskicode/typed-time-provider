"""
Concrete wall-clock implementation.

Wall-clock time is intended only for UNIX timestamps. It should not be used for
elapsed-time measurements or human-readable formatting.
"""

from __future__ import annotations

import time
from collections.abc import Callable
from typing import Generic, overload

from typed_time_provider.conversion import (
    convert_time_unit_to_nanoseconds,
    get_nanoseconds_per_time_unit_base_type,
    resolve_supported_time_unit_base_type,
)
from typed_time_provider.shared.types import (
    DefaultTimeUnit,
    Nanoseconds,
    RequestedHours,
    RequestedMicroseconds,
    RequestedMilliseconds,
    RequestedMinutes,
    RequestedNanoseconds,
    RequestedSeconds,
    TimeUnitType,
    TimeUnitValue,
)


class WallClock(Generic[DefaultTimeUnit]):
    """
    Concrete wall-clock implementation.

    Wall-clock time is intended for capturing UNIX timestamps. It must not be used
    for elapsed-time measurements, deadlines, or duration checks. Human-readable
    formatting is handled separately by TimeFormatter.
    """

    def __init__(
        self,
        preferred_time_unit_type: type[DefaultTimeUnit],
        unix_nanosecond_factory: Callable[[], int] = time.time_ns,
    ) -> None:
        """
        Initialize the wall clock.

        Args:
            preferred_time_unit_type: Typed time unit returned by default when a
                method call does not provide an explicit return_type.
            unix_nanosecond_factory: Zero-argument callable returning the current
                UNIX timestamp in nanoseconds. Defaults to time.time_ns.

        Notes:
            The preferred time unit class is validated eagerly because it is part of the
            hot-path conversion contract. The factory is stored without being called.
            Use TypedTimeProviderRuntimeContractValidator.validate_wall_clock() when the
            injected factory should also fail fast during startup.

        Raises:
            TypedTimeProviderInvalidInputTypeError:
                If preferred_time_unit_type is not a supported time unit class.
        """
        preferred_time_unit_base_type: TimeUnitType = (
            resolve_supported_time_unit_base_type(
                time_unit_type=preferred_time_unit_type,
                argument_name="preferred_time_unit_type",
            )
        )
        self._preferred_nanoseconds_per_time_unit: int = (
            get_nanoseconds_per_time_unit_base_type(
                time_unit_base_type=preferred_time_unit_base_type,
            )
        )
        self._preferred_time_unit_type: type[DefaultTimeUnit] = preferred_time_unit_type
        self._unix_nanosecond_factory: Callable[[], int] = unix_nanosecond_factory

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

        Args:
            return_type: Optional explicit typed time unit for this call. When omitted,
                the clock default unit is used.

        Returns:
            Current UNIX timestamp expressed in the requested or default typed time unit

        Raises:
            TypedTimeProviderInvalidInputTypeError:
                If return_type is not a supported time unit class.
        """

        current_unix_nanoseconds: int = self._unix_nanosecond_factory()

        if return_type is None:
            preferred_time_unit_value: int = (
                current_unix_nanoseconds // self._preferred_nanoseconds_per_time_unit
            )

            return self._preferred_time_unit_type(preferred_time_unit_value)

        return_type_base_type: TimeUnitType = resolve_supported_time_unit_base_type(
            time_unit_type=return_type,
            argument_name="return_type",
        )
        nanoseconds_per_time_unit: int = get_nanoseconds_per_time_unit_base_type(
            time_unit_base_type=return_type_base_type,
        )

        resolved_time_unit_value: int = (
            current_unix_nanoseconds // nanoseconds_per_time_unit
        )

        return return_type(resolved_time_unit_value)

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

        Args:
            delta_time: Typed duration value to add to the current UNIX timestamp.
                Negative values shift the timestamp backwards.
            return_type: Optional explicit typed time unit for the returned timestamp.
                When omitted, the clock default unit is used.

        Returns:
            Shifted UNIX timestamp expressed in the requested or default typed time unit

        Raises:
            TypedTimeProviderInvalidInputTypeError:
                If delta_time is not a supported typed time unit value, or if
                return_type is not a supported time unit class.
        """

        current_unix_nanoseconds: int = self._unix_nanosecond_factory()

        delta_nanoseconds: Nanoseconds = convert_time_unit_to_nanoseconds(
            time_unit_value=delta_time,
        )

        result_unix_nanoseconds: int = current_unix_nanoseconds + int(delta_nanoseconds)

        if return_type is None:
            preferred_time_unit_value: int = (
                result_unix_nanoseconds // self._preferred_nanoseconds_per_time_unit
            )

            return self._preferred_time_unit_type(preferred_time_unit_value)

        return_type_base_type: TimeUnitType = resolve_supported_time_unit_base_type(
            time_unit_type=return_type,
            argument_name="return_type",
        )

        nanoseconds_per_time_unit: int = get_nanoseconds_per_time_unit_base_type(
            time_unit_base_type=return_type_base_type,
        )

        resolved_time_unit_value: int = (
            result_unix_nanoseconds // nanoseconds_per_time_unit
        )

        return return_type(resolved_time_unit_value)

    @property
    def preferred_time_unit_type(self) -> type[DefaultTimeUnit]:
        """
        Return the default typed time unit used when return_type is omitted.
        """
        return self._preferred_time_unit_type

    @property
    def unix_nanosecond_factory(self) -> Callable[[], int]:
        """
        Return the injected UNIX nanosecond factory.
        """
        return self._unix_nanosecond_factory
