from __future__ import annotations

from typed_time_provider.conversion import (
    resolve_supported_time_unit_base_type,
)
from typed_time_provider.monotonic_clock import MonotonicClock
from typed_time_provider.shared._validation import (
    validate_nanosecond_factory,
    validate_time_precision,
)
from typed_time_provider.shared.types import (
    BaseFormattedTimestamp,
    DefaultTimeUnit,
)
from typed_time_provider.time_formatter import TimeFormatter
from typed_time_provider.wall_clock import WallClock


class TypedTimeProviderRuntimeContractValidator:
    """
    Runtime validator for concrete time provider configuration contracts.

    The package keeps constructors lightweight and side-effect free. This validator
    performs optional eager checks for dependency-injected factories, preferred
    time unit types, and formatter precision values.

    Use it at application composition boundaries when invalid provider wiring
    should fail fast during startup instead of failing on first usage.
    """

    def validate_wall_clock(
        self,
        wall_clock: WallClock[DefaultTimeUnit],
    ) -> None:
        """
        Validate a concrete wall-clock provider.

        Args:
            wall_clock: Wall-clock provider instance to validate.

        Raises:
            TypedTimeProviderInvalidInputTypeError:
                If the preferred time unit type or UNIX nanosecond factory
                contract is invalid.
        """
        resolve_supported_time_unit_base_type(
            time_unit_type=wall_clock.preferred_time_unit_type,
            argument_name="wall_clock.preferred_time_unit_type",
        )

        validate_nanosecond_factory(
            nanosecond_factory=wall_clock.unix_nanosecond_factory,
            factory_name="wall_clock.unix_nanosecond_factory",
        )

    def validate_monotonic_clock(
        self,
        monotonic_clock: MonotonicClock[DefaultTimeUnit],
    ) -> None:
        """
        Validate a concrete monotonic-clock provider.

        Args:
            monotonic_clock: Monotonic-clock provider instance to validate.

        Raises:
            TypedTimeProviderInvalidInputTypeError:
                If the preferred time unit type or monotonic nanosecond factory
                contract is invalid.
        """
        resolve_supported_time_unit_base_type(
            time_unit_type=monotonic_clock.preferred_time_unit_type,
            argument_name="monotonic_clock.preferred_time_unit_type",
        )

        validate_nanosecond_factory(
            nanosecond_factory=monotonic_clock.monotonic_nanosecond_factory,
            factory_name="monotonic_clock.monotonic_nanosecond_factory",
        )

    def validate_time_formatter(
        self,
        time_formatter: TimeFormatter[BaseFormattedTimestamp],
    ) -> None:
        """
        Validate a concrete time formatter.

        Args:
            time_formatter: Formatter instance to validate.

        Raises:
            TypedTimeProviderInvalidInputValueError:
                If the formatter default precision is not a supported
                TimePrecision value.
        """
        validate_time_precision(
            time_precision=time_formatter.default_time_precision,
            argument_name="time_formatter.default_time_precision",
        )
