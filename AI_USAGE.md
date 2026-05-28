# Declaración de uso de IA

## Herramientas usadas

- Copilot (GPT-5.4 mini) — para estructurar el notebook, escribir el script de generación, redactar el SQL de carga y preparar el README.

## Qué generé con IA

- [x] Estructura inicial del proyecto reproducible.
- [x] Script de generación de datos sintéticos con pandas, numpy y seed fija.
- [x] SQL de creación y carga del warehouse en DuckDB.
- [x] Consultas OLAP para roll-up, drill-down, slice/dice, pivot, CUBE y comparación distributiva vs holística.

## Qué entendí y modifiqué yo

- Ajusté la generación para que `dollars_sold` siguiera una distribución lognormal con factores por ítem, país y mes.
- Organicé el notebook para que cada operación OLAP aparezca con explicación previa y comentario posterior.
- Añadí una verificación explícita del conteo de combinaciones del `CUBE`.

## Qué NO supe explicar de lo que generó la IA

- Pendiente de completar por el autor después de revisar y defender el notebook.
