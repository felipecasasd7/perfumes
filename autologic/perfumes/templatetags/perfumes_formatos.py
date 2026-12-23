from django import template
register = template.Library()

@register.filter
def cop(value):
    try:
        amount = int(value)
    except (TypeError, ValueError):
        return value
    return f"COP ${amount:,}".replace(",", ".")
