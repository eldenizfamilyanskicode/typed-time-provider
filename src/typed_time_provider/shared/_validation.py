"""
Runtime validation helpers for provider composition contracts.

Constructors intentionally store dependency-injected values without eager calls.
These helpers are used by TypedTimeProviderRuntimeContractValidator to validate
provider wiring at application startup or test setup boundaries.
"""

from __future__ import annotations

from collections.abc import Callable

from typed_time_provider.shared._exceptions import (
    TypedTimeProviderInvalidInputTypeError,
    TypedTimeProviderInvalidInputValueError,
)
from typed_time_provider.shared.types import TimePrecision


def validate_nanosecond_factory(
    nanosecond_factory: Callable[[], int],
    factory_name: str,
) -> None:
    """
    Validate a zero-argument nanosecond factory.

    Args:
        nanosecond_factory: Callable expected to return an int nanosecond value.
        factory_name: Human-readable factory name used in error messages.

    Raises:
        TypedTimeProviderInvalidInputTypeError: If nanosecond_factory is not callable
            or if calling it does not return an int.
    """
    if not callable(nanosecond_factory):
        raise TypedTimeProviderInvalidInputTypeError(
            f"Invalid {factory_name}. Expected callable with no arguments."
        )

    produced_nanoseconds: int = nanosecond_factory()

    if not isinstance(produced_nanoseconds, int):  # pyright: ignore[reportUnnecessaryIsInstance] runtime guard
        raise TypedTimeProviderInvalidInputTypeError(
            f"Invalid {factory_name} result. Expected int."
        )


def validate_time_precision(
    time_precision: object,
    argument_name: str,
) -> None:
    """
    Validate that a runtime object is a supported TimePrecision enum value.

    Args:
        time_precision: Runtime object expected to be a TimePrecision value.
        argument_name: Human-readable argument name used in error messages.

    Raises:
        TypedTimeProviderInvalidInputValueError: If the object is not a TimePrecision
            enum value.
    """
    if isinstance(time_precision, TimePrecision):
        return

    raise TypedTimeProviderInvalidInputValueError(
        f"Invalid {argument_name}. "
        f"Expected TimePrecision enum value. Got: {time_precision!r}."
    )
