from typing import TypeAlias

from base_typed_int import BaseTypedInt


class BaseTimeUnit(BaseTypedInt):
    """Base class for all typed time unit values."""


class Hours(BaseTimeUnit):
    """Typed time value expressed in hours."""


class Minutes(BaseTimeUnit):
    """Typed time value expressed in minutes."""


class Seconds(BaseTimeUnit):
    """Typed time value expressed in seconds."""


class Milliseconds(BaseTimeUnit):
    """Typed time value expressed in milliseconds."""


class Microseconds(BaseTimeUnit):
    """Typed time value expressed in microseconds."""


class Nanoseconds(BaseTimeUnit):
    """Typed time value expressed in nanoseconds."""


TimeUnitValue: TypeAlias = (
    Hours | Minutes | Seconds | Milliseconds | Microseconds | Nanoseconds
)

TimeUnitType: TypeAlias = (
    type[Hours]
    | type[Minutes]
    | type[Seconds]
    | type[Milliseconds]
    | type[Microseconds]
    | type[Nanoseconds]
)


SupportedTimeUnitTypes: TypeAlias = tuple[
    type[Hours]
    | type[Minutes]
    | type[Seconds]
    | type[Milliseconds]
    | type[Microseconds]
    | type[Nanoseconds],
    ...,
]

SUPPORTED_TIME_UNIT_TYPES: SupportedTimeUnitTypes = (
    Hours,
    Minutes,
    Seconds,
    Milliseconds,
    Microseconds,
    Nanoseconds,
)
