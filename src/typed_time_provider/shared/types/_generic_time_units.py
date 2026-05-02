from typing import TypeVar

from typed_time_provider.shared.types._time_units import (
    Hours,
    Microseconds,
    Milliseconds,
    Minutes,
    Nanoseconds,
    Seconds,
    TimeUnitValue,
)

RequestedHours = TypeVar("RequestedHours", bound=Hours)
RequestedMinutes = TypeVar("RequestedMinutes", bound=Minutes)
RequestedSeconds = TypeVar("RequestedSeconds", bound=Seconds)
RequestedMilliseconds = TypeVar("RequestedMilliseconds", bound=Milliseconds)
RequestedMicroseconds = TypeVar("RequestedMicroseconds", bound=Microseconds)
RequestedNanoseconds = TypeVar("RequestedNanoseconds", bound=Nanoseconds)


DefaultTimeUnit = TypeVar(
    "DefaultTimeUnit",
    bound=TimeUnitValue,
    covariant=True,
)
