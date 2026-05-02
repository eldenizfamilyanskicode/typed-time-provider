"""
Exception hierarchy for the typed_time_provider package.

All package-specific exceptions inherit from TypedTimeProviderError, allowing callers
to catch package errors without also catching unrelated built-in exceptions.
"""


class TypedTimeProviderError(Exception):
    """Root exception for all typed_time_provider errors."""


class TypedTimeProviderInvalidInputTypeError(TypedTimeProviderError, TypeError):
    """Raised when an input has unsupported runtime type."""


class TypedTimeProviderInvalidInputValueError(TypedTimeProviderError, ValueError):
    """Raised when an input has unsupported runtime value."""


class TypedTimeProviderInvariantViolationError(TypedTimeProviderError):
    """Raised when an internal invariant or contract is violated."""
