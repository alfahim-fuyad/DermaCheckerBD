from django import template

register = template.Library()

@register.filter(name="dict_get")
def dict_get(mapping, key):
    """Return mapping[key] (or '' when mapping is None or key is missing).

    Works with both dict and Django QuerySet-like objects that expose
    `__getitem__`. Returns '' (the falsy empty string) when the lookup
    fails so the template can safely write `{% if x|dict_get:k %}`.
    """
    if mapping is None:
        return ""
    try:
        return mapping.get(key, "")
    except AttributeError:
        try:
            return mapping[key]
        except (KeyError, TypeError, IndexError):
            return ""
    except (KeyError, TypeError, IndexError):
        return ""
