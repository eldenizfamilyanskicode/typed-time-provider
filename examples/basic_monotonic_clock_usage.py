from __future__ import annotations

from examples._deterministic_nanosecond_factory import (
    DeterministicNanosecondFactory,
)
from typed_time_provider import Milliseconds, MonotonicClock, Nanoseconds


def main() -> None:
    monotonic_nanosecond_factory: DeterministicNanosecondFactory
    monotonic_nanosecond_factory = DeterministicNanosecondFactory(
        initial_nanoseconds=1_000_000_000,
        step_nanoseconds=250_000_000,
    )

    monotonic_clock: MonotonicClock[Milliseconds] = MonotonicClock(
        preferred_time_unit_type=Milliseconds,
        monotonic_nanosecond_factory=(monotonic_nanosecond_factory.produce_nanoseconds),
    )

    started_at_nanoseconds: Nanoseconds = monotonic_clock.now_monotonic(
        return_type=Nanoseconds,
    )

    elapsed_milliseconds: Milliseconds = monotonic_clock.elapsed_since(
        started_at=started_at_nanoseconds,
    )

    has_elapsed_500_milliseconds: bool = monotonic_clock.has_elapsed_since(
        started_at=started_at_nanoseconds,
        elapsed_time=Milliseconds(500),
    )

    deadline_nanoseconds: Nanoseconds = monotonic_clock.now_monotonic_with_delta(
        delta_time=Milliseconds(250),
        return_type=Nanoseconds,
    )

    is_deadline_reached: bool = monotonic_clock.is_deadline_reached(
        deadline_time=deadline_nanoseconds,
    )

    print("Started at nanoseconds:", started_at_nanoseconds)
    print("Elapsed milliseconds:", elapsed_milliseconds)
    print("Has elapsed 500 milliseconds:", has_elapsed_500_milliseconds)
    print("Deadline nanoseconds:", deadline_nanoseconds)
    print("Is deadline reached:", is_deadline_reached)


if __name__ == "__main__":
    main()
