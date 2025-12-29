from django import template

register = template.Library()

@register.filter
def split(value, key):
    """
        Returns the value turned into a list.
    """
    if value:
        return [item.strip() for item in value.split(key)]
    return []

@register.filter
def trim(value):
    """
        Returns the value with leading and trailing whitespace removed.
    """
    if value:
        return value.strip()
    return ''
