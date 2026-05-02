from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from typed_time_provider.shared._exceptions import (
    TypedTimeProviderInvalidInputValueError,
)


def convert_utc_datetime_to_user_datetime(
    utc_datetime: datetime,
    user_timezone_name: str | None,
) -> tuple[datetime, str]:
    """
    Convert a UTC datetime to the requested user timezone.

    Args:
        utc_datetime: Timezone-aware UTC datetime.
        user_timezone_name: IANA timezone name. When None, UTC is used.

    Returns:
        Converted datetime and the timezone label used in formatted output.

    Raises:
        TypedTimeProviderInvalidInputValueError:
            If user_timezone_name is not None and is not a valid IANA timezone.
    """
    if user_timezone_name is None:
        return utc_datetime, "UTC"

    try:
        # Do not add a custom ZoneInfo cache.
        # zoneinfo.ZoneInfo already has internal weak/strong caching.
        user_timezone = ZoneInfo(user_timezone_name)
    except ZoneInfoNotFoundError as exception:
        raise TypedTimeProviderInvalidInputValueError(
            "Invalid timezone name. "
            f"Expected valid IANA timezone string. "
            f"Got: {user_timezone_name!r}."
        ) from exception

    user_datetime: datetime = utc_datetime.astimezone(user_timezone)

    return user_datetime, user_timezone_name
