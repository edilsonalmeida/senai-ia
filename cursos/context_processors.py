from .data import CATEGORIAS, ESCOLA


def site(request):
    """Disponibiliza os dados da escola em todos os templates."""
    return {"escola": ESCOLA, "categorias": CATEGORIAS}
