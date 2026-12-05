# Byte Escola de TI — site de divulgação de cursos (Django)

Site institucional **estático** para divulgar cursos de TI, feito em Django.
Não usa banco de dados: todo o conteúdo fica em `cursos/data.py`.

## Páginas
- `/` — início (destaques, áreas, depoimentos, FAQ)
- `/cursos/` — catálogo com filtro por área (`?categoria=dados`)
- `/cursos/<slug>/` — página do curso (módulos, preço, botão de inscrição via WhatsApp)
- `/sobre/` e `/contato/`

## Como rodar
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```
Acesse http://127.0.0.1:8000

## Como editar o conteúdo
Abra `cursos/data.py`:
- `ESCOLA` — nome, slogan, e-mail, WhatsApp, endereço e redes sociais
- `CATEGORIAS` — áreas exibidas nos filtros
- `CURSOS` — lista de cursos (copie um bloco para criar outro; `destaque=True` mostra na home)
- `DEPOIMENTOS` e `FAQ`

Visual: `cursos/static/cursos/css/style.css` (cores no topo, em `:root`).

## Testes
```bash
python manage.py test
```

## Produção
Em `cursosti/settings.py`, defina `DEBUG = False`, troque a `SECRET_KEY`
e preencha `ALLOWED_HOSTS`. Depois rode `python manage.py collectstatic`
e sirva com Gunicorn + Nginx (ou use WhiteNoise para os arquivos estáticos).
