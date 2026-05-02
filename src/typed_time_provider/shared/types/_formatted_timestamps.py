from base_typed_string import BaseTypedString


class BaseFormattedTimestamp(BaseTypedString):
    """Human-readable formatted timestamp string."""


class HourPrecisionFormattedTimestamp(BaseFormattedTimestamp):
    """Human-readable timestamp formatted with hour precision."""


class MinutePrecisionFormattedTimestamp(BaseFormattedTimestamp):
    """Human-readable timestamp formatted with minute precision."""


class SecondPrecisionFormattedTimestamp(BaseFormattedTimestamp):
    """Human-readable timestamp formatted with second precision."""


class MillisecondPrecisionFormattedTimestamp(BaseFormattedTimestamp):
    """Human-readable timestamp formatted with millisecond precision."""


class MicrosecondPrecisionFormattedTimestamp(BaseFormattedTimestamp):
    """Human-readable timestamp formatted with microsecond precision."""


class NanosecondPrecisionFormattedTimestamp(BaseFormattedTimestamp):
    """Human-readable timestamp formatted with nanosecond precision."""
