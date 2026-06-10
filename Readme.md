# Sistema de Optimización de Fibra Óptica (Algoritmo de Kruskal)

Este proyecto es una aplicación web interactiva desarrollada en Python utilizando la librería **Streamlit**. Su objetivo principal es automatizar el cálculo del **Árbol de Expansión Mínimo (Minimum Spanning Tree - MST)** aplicado a una red de ciudades del Ecuador, optimizando los tiempos de conexión (o distancias) entre ellas.

Este proyecto fue desarrollado por **Richard Soria** como una actividad formativa para la asignatura de **Matemáticas Discretas 2**.

## 🚀 Características Principales

La aplicación está diseñada bajo el patrón de arquitectura **Modelo-Vista-Controlador (MVC)** y cuenta con las siguientes funcionalidades:

1. **📋 Datos Originales**: Muestra una matriz tabular interactiva con todas las rutas disponibles entre las distintas ciudades y sus tiempos de conexión en horas.
2. **⚙️ Log de Procesamiento**: Presenta el paso a paso de la ejecución voraz del Algoritmo de Kruskal (Union-Find). Muestra qué rutas son aceptadas, cuáles son rechazadas por formar ciclos y aquellas que se omiten una vez alcanzada la condición de parada ($n-1$ aristas).
3. **🗺️ Grafo Resultante**: Genera y renderiza dinámicamente la topología óptima de la red utilizando código DOT (Graphviz), visualizando únicamente las conexiones que forman el Árbol de Expansión Mínimo.

## 🛠️ Tecnologías Utilizadas

- **[Python 3](https://www.python.org/)** - Lenguaje de programación principal.
- **[Streamlit](https://streamlit.io/)** - Framework para la creación de la interfaz web interactiva.
- **[Pandas](https://pandas.pydata.org/)** - Librería para la estructuración y visualización tabular de los datos.
- **Algoritmo de Kruskal (Union-Find)** - Implementación matemática para la optimización de grafos.

## 📦 Instalación y Requisitos

Para ejecutar este proyecto de manera local, asegúrate de tener Python instalado en tu sistema. Luego, instala las dependencias necesarias:

```bash
pip install streamlit pandas
```

*Nota: La visualización del grafo resultante (`st.graphviz_chart`) requiere que la herramienta [Graphviz](https://graphviz.org/download/) esté instalada en el sistema operativo y añadida al PATH.*

## ▶️ Cómo ejecutar la aplicación

Una vez instaladas las dependencias, navega hasta el directorio del proyecto y ejecuta el siguiente comando en tu terminal:

```bash
streamlit run P3-S11-Actividad-Formativa-Richard-Soria.py
```

Esto abrirá automáticamente una nueva pestaña en tu navegador web predeterminado (típicamente en `http://localhost:8501`) donde podrás interactuar con la aplicación.

## 👨‍💻 Autor

- **Richard Soria**
- **Asignatura:** Matemáticas Discretas II
