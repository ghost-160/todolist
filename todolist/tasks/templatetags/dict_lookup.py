from django import template

register = template.Library()


@register.filter
def dict_lookup(dictionary, key):
    """
    Template filter to look up values in a dictionary.
    Usage: {{ dict|dict_lookup:key }}
    """
    if isinstance(dictionary, dict):
        return dictionary.get(key)
    return None
