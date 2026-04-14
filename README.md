# 🏨 Hotel Booking Data Ecosystem: Pipeline & Dashboard

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_svg)](https://pipelinehotelbooking-cb5crae9hzdpfvh9ucb4um.streamlit.app/)
[![GitHub Pages](https://img.shields.io/badge/Documentation-GitHub_Pages-blue)](https://maria2002gue.github.io/pipeline_hotel_booking/)

## 📋 Descripción del Proyecto
Este ecosistema funcional de datos permite transformar registros crudos de la industria hotelera en un producto de software interactivo. Se implementó un pipeline para la limpieza y transformación de 119k registros, culminando en un **Dashboard Analítico** desplegado en la nube para la toma de decisiones basada en datos.

---

## 🏗️ Arquitectura de la Solución (Pipeline ETL)

El proyecto sigue el flujo estándar de ingeniería de datos detallado en el cuaderno `notebooks/pipeline_limpieza.ipynb`:

1.  **Ingesta (Extract):** Extracción de datos desde fuentes CSV (`hotel_bookings.csv`).
2.  **Transformación (Transform):** * **Limpieza:** Manejo de valores nulos en variables críticas (`agent`, `company`, `children`).
    * **Normalización:** Tipado de datos temporales (`datetime`) y eliminación de registros inconsistentes (0 huéspedes).
    * **Ordenamiento:** Estructuración cronológica para visualizaciones de series de tiempo.
3.  **Carga (Load):** Exportación del dataset optimizado `data/hotel_bookings_cleaned.csv` para maximizar el rendimiento de la aplicación final.

---

## 🚀 Funcionalidades del Dashboard
La aplicación interactiva, desarrollada con **Streamlit**, ofrece:
* **Métricas de Desempeño (KPIs):** Visualización en tiempo real del volumen de reservas, cancelaciones y anticipación de compra (*Lead Time*).
* **Filtros Multivariables:** Segmentación dinámica por tipo de hotel y segmento de mercado.
* **Control de Errores:** Sistema de validación que previene fallos de renderizado ante selecciones vacías.
* **Exploración de Datos:** Tabla detallada expansible para auditoría de registros individuales.

---

## ⚖️ Evaluación Ética y Responsabilidad de Datos

Como parte de los criterios de calidad y ética profesional:

* **Privacidad:** Los datos están anonimizados. No se procesa información de identificación personal (PII), cumpliendo con principios de minimización de datos.
* **Análisis de Sesgo:** Se reconoce un sesgo geográfico predominante hacia el mercado europeo. Se recomienda cautela al extrapolar estas conclusiones a contextos hoteleros latinoamericanos.
* **Supervisión Humana:** Este software es una herramienta de soporte a la decisión (*Decision Support System*). Las políticas de precios y cancelaciones no deben ser automatizadas sin la validación periódica de un experto humano.

---

## 🛠️ Stack Tecnológico
* **Lenguaje:** Python 3.13
* **Análisis:** Pandas, NumPy
* **Visualización:** Plotly Express
* **Deploy:** Streamlit Cloud & GitHub Pages

---

## 📁 Estructura del Repositorio
```text
├── data/               # Datasets (Crudo y Procesado)
├── notebooks/          # ETL Pipeline (Jupyter Notebook)
├── main.py             # Código fuente del Dashboard
├── requirements.txt    # Dependencias del sistema
└── README.md           # Documentación técnica
