from django import template

register = template.Library()


@register.filter
def brl(valor):
    """Formata um número como moeda brasileira: 1297.5 -> R$ 1.297,50"""
    try:
        valor = float(valor)
    except (TypeError, ValueError):
        return valor
    texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"
