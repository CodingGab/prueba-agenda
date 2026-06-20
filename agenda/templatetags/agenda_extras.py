from django import template

register = template.Library()

MESES = {
    1: "Enero",
    2: "Febrero",
    3: "Marzo",
    4: "Abril",
    5: "Mayo",
    6: "Junio",
    7: "Julio",
    8: "Agosto",
    9: "Septiembre",
    10: "Octubre",
    11: "Noviembre",
    12: "Diciembre",
}


@register.filter
def fecha_corta(value):
    """Devuelve una fecha con el formato '12 de Mayo' sin importar el año."""
    if not value:
        return ""
    return f"{value.day} de {MESES.get(value.month, '')}"
