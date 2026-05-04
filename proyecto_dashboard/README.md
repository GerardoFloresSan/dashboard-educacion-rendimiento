# Dashboard de Educación y Rendimiento Económico

Este proyecto convierte un análisis realizado originalmente en Google Colab en una página web interactiva desarrollada con **Streamlit**, **Pandas** y **Plotly**.

El dashboard permite analizar la relación entre educación, ocupación, ingresos, horas trabajadas, estudios adicionales y clasificación de rendimiento económico.

---

## 1. Estructura del proyecto

```text
proyecto_dashboard/
├── app.py
├── data/
│   └── Equipo5_EducacionRendimiento.csv
├── requirements.txt
└── README.md
```

---

## 2. Objetivo del proyecto

El objetivo es construir un dashboard web interactivo que permita explorar información relacionada con el nivel educativo y el rendimiento económico de las personas.

El sistema realiza limpieza de datos, creación de variables calculadas, clasificación de rendimiento económico y visualización mediante gráficos interactivos.

---

## 3. Lógica principal del análisis

El dashboard aplica las siguientes reglas:

1. Carga el archivo CSV usando encoding UTF-8.
2. Redondea los valores numéricos a 2 decimales.
3. Elimina registros donde `Tipo_Ocupacion` sea `Desempleado`.
4. Elimina registros donde `Edad` sea menor a 22 y `Nivel_Educativo` sea `Universitario`.
5. Elimina registros donde `Tipo_Ocupacion` sea `Formal` e `Ingreso_Mensual` sea menor a 1130.
6. Elimina registros donde `Horas_Trabajadas_Semana` sea igual a 0.
7. Crea la variable `Ingreso_por_hora_trabajada`.
8. Calcula puntajes por educación, ocupación e ingreso.
9. Genera el campo `Total_Rendimiento_Score`.
10. Clasifica a cada persona en:
    - Alto rendimiento económico
    - Rendimiento medio
    - Bajo rendimiento

---

## 4. Instalación de dependencias

Primero, abre una terminal dentro de la carpeta del proyecto.

Luego instala las dependencias con:

```bash
pip install -r requirements.txt
```

---

## 5. Ejecución local del dashboard

Para ejecutar la aplicación, usa el siguiente comando:

```bash
streamlit run app.py
```

Después de ejecutar el comando, Streamlit abrirá la página web en el navegador.

Normalmente se visualizará en una dirección similar a:

```text
http://localhost:8501
```

---

## 6. Visualizaciones incluidas

El dashboard incluye las siguientes visualizaciones interactivas:

1. Ingreso promedio por nivel educativo.
2. Distribución del ingreso mensual por tipo de ocupación.
3. Relación entre horas trabajadas e ingreso mensual, coloreada por tipo de ocupación.
4. Proporción de personas con estudios adicionales según zona.
5. Proporción de personas con estudios adicionales según departamento.
6. Ranking de departamentos por proporción de alto rendimiento económico.
7. Cantidad de personas por clasificación de rendimiento económico.

Además, incluye:

- Métricas principales en tarjetas.
- Filtros interactivos en la barra lateral.
- Tabla interactiva con los datos filtrados.
- Conclusiones automáticas generadas a partir de los resultados calculados.

---

## 7. Cómo subir el proyecto a Streamlit Cloud

Para publicar el dashboard en Streamlit Cloud, sigue estos pasos:

1. Crea un repositorio en GitHub.
2. Sube la carpeta completa del proyecto con esta estructura:

```text
proyecto_dashboard/
├── app.py
├── data/
│   └── Equipo5_EducacionRendimiento.csv
├── requirements.txt
└── README.md
```

3. Ingresa a Streamlit Cloud.
4. Conecta tu cuenta de GitHub.
5. Selecciona el repositorio donde subiste el proyecto.
6. En el campo principal del archivo de ejecución, coloca:

```text
app.py
```

7. Haz clic en **Deploy**.

Streamlit instalará automáticamente las dependencias indicadas en `requirements.txt` y publicará la página web.

---

## 8. Tecnologías utilizadas

- Python
- Pandas
- Plotly
- Streamlit

---

## 9. Recomendación final

Antes de subir el proyecto a Streamlit Cloud, prueba primero la aplicación de manera local con:

```bash
streamlit run app.py
```

Así podrás validar que el archivo CSV carga correctamente, que los filtros funcionan y que todas las visualizaciones se muestran sin errores.
