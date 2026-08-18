from datetime import UTC, datetime


def utc_now():
    return datetime.now(UTC).replace(tzinfo=None)


def utc_time():
    return utc_now().time().replace(microsecond=0)
