# fastapi-saas
Plantilla con FastAPI + Poetry + Pytest.

## Requisitos
- Python 3.13
- Poetry 2.x

## Instalación
poetry install

## Tests
poetry run pytest -q

## Servidor
poetry run uvicorn src.app.main:app --reload --port 8000
