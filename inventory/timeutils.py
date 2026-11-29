"""Time helpers (uses the deprecated naive-UTC API)."""
import datetime


def utc_now():
    return datetime.datetime.utcnow()


def iso_timestamp(moment=None):
    moment = moment or utc_now()
    return moment.replace(microsecond=0).isoformat() + "Z"


def days_between(start, end):
    return (end.date() - start.date()).days
