from __future__ import annotations


class DeterministicNanosecondFactory:
    """
    Deterministic nanosecond producer for examples.

    This object is useful when examples must be repeatable and should not depend
    on real system time.
    """

    def __init__(
        self,
        initial_nanoseconds: int,
        step_nanoseconds: int,
    ) -> None:
        self._current_nanoseconds: int = initial_nanoseconds
        self._step_nanoseconds: int = step_nanoseconds

    def produce_nanoseconds(self) -> int:
        produced_nanoseconds: int = self._current_nanoseconds
        self._current_nanoseconds = self._current_nanoseconds + self._step_nanoseconds

        return produced_nanoseconds
