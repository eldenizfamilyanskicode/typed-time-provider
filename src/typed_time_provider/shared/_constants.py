"""
Integer conversion constants for supported time units.

The package uses nanoseconds as the canonical internal precision and converts
to lower precision units only at explicit API boundaries.
"""

SECONDS_IN_MINUTE: int = 60
SECONDS_IN_HOUR: int = 3_600

MILLISECONDS_IN_SECOND: int = 1_000
MICROSECONDS_IN_SECOND: int = 1_000_000
NANOSECONDS_IN_SECOND: int = 1_000_000_000

NANOSECONDS_IN_MICROSECOND: int = 1_000
NANOSECONDS_IN_MILLISECOND: int = 1_000_000
NANOSECONDS_IN_MINUTE: int = NANOSECONDS_IN_SECOND * SECONDS_IN_MINUTE
NANOSECONDS_IN_HOUR: int = NANOSECONDS_IN_SECOND * SECONDS_IN_HOUR
