from django.http import Http404
from django.shortcuts import render

from .data import CATEGORIAS, CURSOS, DEPOIMENTOS, FAQ, get_curso


def _com_categoria(curso):
    return {**curso, "categoria_nome": CATEGORIAS.get(curso["categoria"], ""),
            "valor_parcela": round(curso["preco"] / curso["parcelas"], 2)}


def home(request):
    destaques = [_com_categoria(c) for c in CURSOS if c["destaque"]]
    return render(request, "cursos/home.html", {
        "destaques": destaques,
        "total_cursos": len(CURSOS),
        "depoimentos": DEPOIMENTOS,
        "faq": FAQ,
    })


def lista_cursos(request):
    categoria = request.GET.get("categoria", "")
    cursos = [_com_categoria(c) for c in CURSOS]
    if categoria in CATEGORIAS:
        cursos = [c for c in cursos if c["categoria"] == categoria]
    else:
        categoria = ""
    return render(request, "cursos/lista.html", {
        "cursos": cursos,
        "categoria_ativa": categoria,
    })


def detalhe_curso(request, slug):
    curso = get_curso(slug)
    if curso is None:
        raise Http404("Curso não encontrado")
    curso = _com_categoria(curso)
    relacionados = [_com_categoria(c) for c in CURSOS
                    if c["categoria"] == curso["categoria"] and c["slug"] != slug][:3]
    return render(request, "cursos/detalhe.html", {
        "curso": curso,
        "relacionados": relacionados,
    })


def sobre(request):
    return render(request, "cursos/sobre.html")


def contato(request):
    return render(request, "cursos/contato.html")
