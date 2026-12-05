from django.test import SimpleTestCase
from django.urls import reverse

from .data import CURSOS
from .templatetags.formatos import brl


class PaginasTests(SimpleTestCase):
    def test_paginas_principais(self):
        for nome in ["home", "lista_cursos", "sobre", "contato"]:
            self.assertEqual(self.client.get(reverse(nome)).status_code, 200, nome)

    def test_todos_os_cursos_abrem(self):
        for curso in CURSOS:
            r = self.client.get(reverse("detalhe_curso", args=[curso["slug"]]))
            self.assertContains(r, curso["titulo"])

    def test_filtro_categoria(self):
        r = self.client.get(reverse("lista_cursos") + "?categoria=dados")
        self.assertContains(r, "Análise de Dados")
        self.assertNotContains(r, "UX/UI Design")

    def test_curso_inexistente(self):
        self.assertEqual(self.client.get("/cursos/nao-existe/").status_code, 404)

    def test_formato_brl(self):
        self.assertEqual(brl(1297.5), "R$ 1.297,50")
