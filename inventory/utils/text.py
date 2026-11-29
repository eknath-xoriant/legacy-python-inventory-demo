"""Text helpers."""
import re

_SLUG = re.compile(r"[^a-z0-9]+")


def slugify(value):
    return _SLUG.sub("-", value.lower()).strip("-")


def truncate(value, length=20, suffix="..."):
    if len(value) <= length:
        return value
    return value[: length - len(suffix)] + suffix


def title_case(value):
    return " ".join(word.capitalize() for word in value.split())
