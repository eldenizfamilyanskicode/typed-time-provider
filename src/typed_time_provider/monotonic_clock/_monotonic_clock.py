"""
Concrete monotonic clock implementation.

Monotonic time is intended for durations, deadlines, and elapsed-time checks.
It must not be treated as a wall-clock UNIX timestamp.
"""

from __future__ import annotations

import time
from collections.abc import Callable
from typing import Generic, cast, overload

from typed_time_provider.conversion import (
    convert_nanoseconds_to_time_unit,
    convert_time_unit_to_nanoseconds,
    get_nanoseconds_per_time_unit_base_type,
    resolve_supported_time_unit_base_type,
)
from typed_time_provider.shared._exceptions import (
    TypedTimeProviderInvalidInputValueError,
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


class MonotonicClock(Generic[DefaultTimeUnit]):
    """
    Concrete monotonic clock provider.

    The clock reads a monotonic system timer and returns typed elapsed-time
    values. Monotonic values are suitable for measuring durations and deadlines,
    but they are not UNIX timestamps and must not be formatted as calendar time.

    This class is intentionally concrete. Application services should usually
    depend on `MonotonicClockInterface[...]` and receive `MonotonicClock(...)`
    through dependency injection.
    """

    def __init__(
        self,
        preferred_time_unit_type: type[DefaultTimeUnit],
        monotonic_nanosecond_factory: Callable[[], int] = time.monotonic_ns,
    ) -> None:
        """
        Initialize the monotonic clock.

        Args:
            preferred_time_unit_type: Typed time unit class returned by default
                when a method call does not provide an explicit return_type.
            monotonic_nanosecond_factory: Zero-argument callable returning the
                current monotonic timer value in nanoseconds. Defaults to
                time.monotonic_ns.

        Notes:
            The preferred time unit class is validated eagerly because it is part
            of the hot-path conversion contract. The factory is stored without
            being called. Use
            TypedTimeProviderRuntimeContractValidator.validate_monotonic_clock() when
            the injected factory should also fail fast during startup.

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
        self._monotonic_nanosecond_factory: Callable[[], int] = (
            monotonic_nanosecond_factory
        )

    @overload
    def now_monotonic(self, return_type: type[RequestedHours]) -> RequestedHours: ...

    @overload
    def now_monotonic(
        self,
        return_type: type[RequestedMinutes],
    ) -> RequestedMinutes: ...

    @overload
    def now_monotonic(
        self,
        return_type: type[RequestedSeconds],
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
            return_type: Optional explicit typed time unit class for this call.
                When omitted, the clock default unit is used.

        Returns:
            Current monotonic timer value expressed in the requested or default
            typed time unit.

        Raises:
            TypedTimeProviderInvalidInputTypeError:
                If return_type is not a supported time unit class.
        """
        current_monotonic_nanoseconds: int = self._monotonic_nanosecond_factory()

        if return_type is None:
            preferred_time_unit_value: int = (
                current_monotonic_nanoseconds
                // self._preferred_nanoseconds_per_time_unit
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
            current_monotonic_nanoseconds // nanoseconds_per_time_unit
        )

        return return_type(resolved_time_unit_value)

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
            delta_time: Typed duration value to add to the current monotonic
                timer value. Negative values shift the result backwards.
            return_type: Optional explicit typed time unit class for the returned
                value. When omitted, the clock default unit is used.

        Returns:
            Shifted monotonic timer value expressed in the requested or default
            typed time unit.

        Raises:
            TypedTimeProviderInvalidInputTypeError:
                If delta_time is not a supported typed time unit value, or if
                return_type is not a supported time unit class.
        """
        current_monotonic_nanoseconds: int = self._monotonic_nanosecond_factory()
        delta_nanoseconds: Nanoseconds = convert_time_unit_to_nanoseconds(
            time_unit_value=delta_time,
        )
        result_monotonic_nanoseconds: int = current_monotonic_nanoseconds + int(
            delta_nanoseconds
        )

        if return_type is None:
            preferred_time_unit_value: int = (
                result_monotonic_nanoseconds
                // self._preferred_nanoseconds_per_time_unit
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
            result_monotonic_nanoseconds // nanoseconds_per_time_unit
        )

        return return_type(resolved_time_unit_value)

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

        Args:
            started_at: Previously captured monotonic timer value expressed as a
                supported typed time unit.
            return_type: Optional explicit typed time unit class for the returned
                duration. When omitted, the clock default unit is used.

        Returns:
            Elapsed duration expressed in the requested or default typed time unit.

        Raises:
            TypedTimeProviderInvalidInputTypeError:
                If started_at is not a supported typed time unit value, or if
                return_type is not a supported time unit class.
            TypedTimeProviderInvalidInputValueError:
                If started_at is greater than the current monotonic timer value.
        """
        resolved_return_type: TimeUnitType = self._resolve_return_type(
            return_type=return_type,
        )

        started_at_nanoseconds: Nanoseconds = convert_time_unit_to_nanoseconds(
            time_unit_value=started_at,
        )
        current_monotonic_nanoseconds: Nanoseconds = Nanoseconds(
            self._monotonic_nanosecond_factory()
        )

        elapsed_nanoseconds: Nanoseconds = self._calculate_elapsed_nanoseconds(
            started_at_nanoseconds=started_at_nanoseconds,
            current_monotonic_nanoseconds=current_monotonic_nanoseconds,
        )

        return convert_nanoseconds_to_time_unit(
            nanoseconds=elapsed_nanoseconds,
            time_unit_type=resolved_return_type,
        )

    def has_elapsed_since(
        self,
        started_at: TimeUnitValue,
        elapsed_time: TimeUnitValue,
    ) -> bool:
        """
        Return whether the requested duration has elapsed since started_at.

        Args:
            started_at: Previously captured monotonic timer value expressed as a
                supported typed time unit.
            elapsed_time: Required elapsed duration expressed as a supported
                typed time unit. The value must be non-negative.

        Returns:
            True when elapsed_time has elapsed, otherwise False.

        Raises:
            TypedTimeProviderInvalidInputTypeError:
                If started_at or elapsed_time is not a supported typed time unit
                value.
            TypedTimeProviderInvalidInputValueError:
                If started_at is greater than the current monotonic timer value,
                or if elapsed_time is negative.
        """
        started_at_nanoseconds: Nanoseconds = convert_time_unit_to_nanoseconds(
            time_unit_value=started_at,
        )
        required_elapsed_nanoseconds: Nanoseconds = convert_time_unit_to_nanoseconds(
            time_unit_value=elapsed_time,
        )

        self._validate_non_negative_nanoseconds(
            value=required_elapsed_nanoseconds,
            value_name="elapsed_time",
        )

        current_monotonic_nanoseconds: Nanoseconds = Nanoseconds(
            self._monotonic_nanosecond_factory()
        )

        elapsed_nanoseconds: Nanoseconds = self._calculate_elapsed_nanoseconds(
            started_at_nanoseconds=started_at_nanoseconds,
            current_monotonic_nanoseconds=current_monotonic_nanoseconds,
        )

        return elapsed_nanoseconds >= required_elapsed_nanoseconds

    def is_deadline_reached(
        self,
        deadline_time: TimeUnitValue,
    ) -> bool:
        """
        Return whether a monotonic deadline has been reached.

        Args:
            deadline_time: Monotonic deadline value expressed as a supported
                typed time unit. The value must be non-negative.

        Returns:
            True when the current monotonic timer value is greater than or equal
            to deadline_time, otherwise False.

        Raises:
            TypedTimeProviderInvalidInputTypeError:
                If deadline_time is not a supported typed time unit value.
            TypedTimeProviderInvalidInputValueError:
                If deadline_time is negative.
        """
        deadline_nanoseconds: Nanoseconds = convert_time_unit_to_nanoseconds(
            time_unit_value=deadline_time,
        )

        self._validate_non_negative_nanoseconds(
            value=deadline_nanoseconds,
            value_name="deadline_time",
        )

        current_monotonic_nanoseconds: Nanoseconds = Nanoseconds(
            self._monotonic_nanosecond_factory()
        )

        return current_monotonic_nanoseconds >= deadline_nanoseconds

    def _resolve_return_type(
        self,
        return_type: TimeUnitType | None,
    ) -> TimeUnitType:
        """
        Resolve an optional per-call return type to an effective typed time unit.

        Args:
            return_type: Explicit typed time unit class requested by the caller,
                or None.

        Returns:
            The explicit return type when provided, otherwise the already
            validated clock default.

        Raises:
            TypedTimeProviderInvalidInputTypeError:
                If return_type is not a supported time unit class.
        """
        if return_type is None:
            return cast(TimeUnitType, self._preferred_time_unit_type)

        resolve_supported_time_unit_base_type(
            time_unit_type=return_type,
            argument_name="return_type",
        )

        return return_type

    def _calculate_elapsed_nanoseconds(
        self,
        started_at_nanoseconds: Nanoseconds,
        current_monotonic_nanoseconds: Nanoseconds,
    ) -> Nanoseconds:
        """
        Calculate non-negative elapsed duration between two monotonic timer values.

        Args:
            started_at_nanoseconds: Start monotonic timer value in nanoseconds.
            current_monotonic_nanoseconds: Current monotonic timer value in
                nanoseconds.

        Returns:
            Non-negative elapsed duration.

        Raises:
            TypedTimeProviderInvalidInputValueError:
                If started_at_nanoseconds is greater than
                current_monotonic_nanoseconds.
        """
        if started_at_nanoseconds > current_monotonic_nanoseconds:
            raise TypedTimeProviderInvalidInputValueError(
                "Invalid monotonic start value. "
                "Expected started_at to be less than or equal to the current "
                "monotonic timer value."
            )

        return Nanoseconds(current_monotonic_nanoseconds - started_at_nanoseconds)

    def _validate_non_negative_nanoseconds(
        self,
        value: Nanoseconds,
        value_name: str,
    ) -> None:
        """
        Validate that a nanosecond value is non-negative.

        Args:
            value: Nanosecond value to validate.
            value_name: Human-readable argument name used in the error message.

        Raises:
            TypedTimeProviderInvalidInputValueError:
                If value is negative.
        """
        if value >= 0:
            return

        raise TypedTimeProviderInvalidInputValueError(
            f"Invalid {value_name}. Expected non-negative duration or monotonic value. "
            f"Got: {int(value)} nanoseconds."
        )

    @property
    def preferred_time_unit_type(self) -> type[DefaultTimeUnit]:
        """
        Return the default typed time unit used when return_type is omitted.
        """
        return self._preferred_time_unit_type

    @property
    def monotonic_nanosecond_factory(self) -> Callable[[], int]:
        """
        Return the injected monotonic nanosecond factory.
        """
        return self._monotonic_nanosecond_factory
