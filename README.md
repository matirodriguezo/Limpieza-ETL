# Automated Data Cleaning Pipeline (ETL)

## Descripción
Este proyecto es un script de ingeniería de datos diseñado para automatizar el proceso de **Extracción, Transformación y Carga (ETL)** de datasets inconsistentes. El objetivo es convertir datos "sucios" (con errores de formato, nulos y valores atípicos) en datos listos para el análisis estadístico o modelos de Machine Learning.

## Características Técnicas
* **Limpieza de Strings:** Normalización de nombres y ciudades mediante técnicas de saneamiento de texto.
* **Estandarización de Fechas:** Manejo de múltiples formatos de fecha y corrección de registros inválidos.
* **Detección Estadística de Outliers:** Implementación del método del **Rango Intercuartílico (IQR)** para identificar y mitigar valores atípicos.
* **Imputación de Datos:** Uso de métricas de tendencia central (media) para el tratamiento de valores nulos (NaN).
* **Sistema de Logging:** Generación automática de reportes de auditoría para trazabilidad del proceso.

## Tecnologías Utilizadas
* **Python 3.x**
* **Pandas:** Manipulación y análisis de estructuras de datos.
* **NumPy:** Operaciones matemáticas y manejo de nulos.

## Estructura del Proyecto
```text
├── data/           # Datasets (Input/Output)
├── logs/           # Reportes de ejecución
├── src/            # Código fuente (Generador y Limpiador)
└── README.md       # Documentación