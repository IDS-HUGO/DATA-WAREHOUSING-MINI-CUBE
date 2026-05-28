# Proyecto Data Warehouse

Este repositorio contiene un mini data warehouse en DuckDB con datos sintéticos, un notebook reproducible y los scripts para generar el dataset.

## Estructura

- `notebook.ipynb`: análisis completo y operaciones OLAP.
- `scripts/01_generate_data.py`: genera los CSV sintéticos en `data/`.
- `scripts/02_build_warehouse.sql`: crea y carga las tablas en DuckDB.
- `data/`: CSVs generados.
- `AI_USAGE.md`: declaración de uso de IA.

## Requisitos

Usa Python 3.11 o superior y las dependencias declaradas en `pyproject.toml`.

## Ejecución

1. Instala dependencias con `uv sync`.
2. Genera los CSVs con `uv run python scripts/01_generate_data.py`.
3. Abre `notebook.ipynb` y ejecuta las celdas en orden.
4. El notebook crea `warehouse.duckdb` en la raíz del proyecto.

## Exportación

Para entregar en PDF, exporta el notebook con `jupyter nbconvert --to pdf notebook.ipynb` o desde la interfaz de VS Code/Jupyter.
