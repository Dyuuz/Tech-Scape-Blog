from django import template
from django.utils import timezone

register = template.Library()

# (minutes per unit, singular name), largest first
_UNITS = (
    (43200, "month"),
    (1440, "day"),
    (60, "hour"),
)


@register.filter
def time_ago(value):
    """Turn a datetime into '5 minutes ago', '1 hour ago', '3 months ago'."""
    if not value:
        return ""

    minutes = max(int((timezone.now() - value).total_seconds() // 60), 0)

    for size, name in _UNITS:
        if minutes >= size:
            count = minutes // size
            return f"{count} {name}{'' if count == 1 else 's'} ago"

    return f"{minutes} minute{'' if minutes == 1 else 's'} ago"
