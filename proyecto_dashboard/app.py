# app.py
# Dashboard de Educación y Rendimiento Económico
# Proyecto desarrollado con Streamlit, Pandas y Plotly.

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ============================================================
# 1. CONFIGURACIÓN GENERAL DE LA PÁGINA
# ============================================================
st.set_page_config(
    page_title="Dashboard de Educación y Rendimiento Económico",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 2. ESTILOS VISUALES
# ============================================================
st.markdown(
    """
    <style>
        :root {
            color-scheme: light !important;
        }

        html, body, .stApp {
            background-color: #ffffff !important;
            color: #0f172a !important;
        }

        [data-testid="stAppViewContainer"] {
            background-color: #ffffff !important;
        }

        [data-testid="stHeader"] {
            background-color: #ffffff !important;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1180px;
        }

        /* Títulos principales */
        .main-title {
            font-size: 2.2rem;
            font-weight: 800;
            color: #0f172a !important;
            margin-bottom: 0.3rem;
        }

        .subtitle {
            font-size: 1rem;
            color: #475569 !important;
            margin-bottom: 1.5rem;
        }

        .section-title {
            font-size: 1.25rem;
            font-weight: 800;
            color: #0f172a !important;
            margin-top: 1.8rem;
            margin-bottom: 0.8rem;
        }

        p, span, label, div {
            color: inherit;
        }

        /* Caja de introducción */
        .info-box {
            background: #f8fafc;
            border: 1px solid #dbe3ee;
            border-left: 5px solid #2563eb;
            border-radius: 10px;
            padding: 1rem 1.2rem;
            color: #334155 !important;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
            line-height: 1.6;
        }

        .info-box * {
            color: #334155 !important;
        }

        /* Tarjetas métricas */
        .metric-card {
            background: #ffffff;
            border: 1px solid #dbe3ee;
            border-radius: 10px;
            padding: 1rem;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.06);
            min-height: 120px;
            height: 120px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }

        .metric-label {
            color: #64748b !important;
            font-size: 0.82rem;
            font-weight: 700;
        }

        .metric-value {
            color: #0f172a !important;
            font-size: 1.55rem;
            font-weight: 800;
            line-height: 1.2;
        }

        .metric-help {
            color: #64748b !important;
            font-size: 0.74rem;
        }

        div[data-testid="column"] > div {
            height: 100%;
        }

        /* Sidebar clara */
        section[data-testid="stSidebar"] {
            background-color: #f8fafc !important;
            border-right: 1px solid #e2e8f0;
        }

        section[data-testid="stSidebar"] * {
            color: #0f172a !important;
        }

        section[data-testid="stSidebar"] label {
            color: #0f172a !important;
            font-weight: 700 !important;
        }

        section[data-testid="stSidebar"] [data-baseweb="select"] > div {
            background-color: #ffffff !important;
            border: 1px solid #cbd5e1 !important;
            color: #0f172a !important;
        }

        section[data-testid="stSidebar"] [data-baseweb="tag"] {
            background-color: #dbeafe !important;
            color: #1e3a8a !important;
        }

        section[data-testid="stSidebar"] input {
            color: #0f172a !important;
            background-color: #ffffff !important;
        }

        /* Dataframe */
        div[data-testid="stDataFrame"] {
            background-color: #ffffff !important;
            border: 1px solid #cbd5e1;
            border-radius: 10px;
            overflow: hidden;
        }

        div[data-testid="stDataFrame"] * {
            color-scheme: light !important;
        }

        /* Textos generales de Streamlit */
        .stMarkdown, .stMarkdown p, .stMarkdown li {
            color: #334155 !important;
        }

        h1, h2, h3, h4, h5, h6 {
            color: #0f172a !important;
        }

        .stCaptionContainer, .stCaptionContainer p {
            color: #64748b !important;
        }

        /* Conclusiones */
        .conclusion-box {
            background: #f8fafc;
            border: 1px solid #dbe3ee;
            border-radius: 10px;
            padding: 1.2rem 1.4rem;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
            color: #334155 !important;
            line-height: 1.65;
        }

        .conclusion-box * {
            color: #334155 !important;
        }

        .conclusion-box b {
            color: #0f172a !important;
        }

        hr {
            border-color: #e2e8f0 !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)
# ============================================================
# 3. CONSTANTES DEL PROYECTO
# ============================================================
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "Equipo5_EducacionRendimiento.csv"

REQUIRED_COLUMNS = [
    "ID_Persona",
    "Edad",
    "Sexo",
    "Departamento",
    "Zona",
    "Nivel_Educativo",
    "Tipo_Ocupacion",
    "Horas_Trabajadas_Semana",
    "Ingreso_Mensual",
    "Tiene_Estudios_Adicionales"
]

ORDEN_NIVEL_EDUCATIVO = [
    "Sin estudios",
    "Primaria",
    "Secundaria",
    "Técnico",
    "Universitario"
]

ORDEN_RENDIMIENTO = [
    "Alto rendimiento económico",
    "Rendimiento medio",
    "Bajo rendimiento"
]

PUNTAJE_EDUCATIVO = {
    "Sin estudios": 1,
    "Primaria": 2,
    "Secundaria": 3,
    "Técnico": 4,
    "Universitario": 5
}

PUNTAJE_OCUPACION = {
    "Informal": 2,
    "Formal": 3
}


# ============================================================
# 4. FUNCIONES DE CARGA, VALIDACIÓN Y LIMPIEZA
# ============================================================
@st.cache_data(show_spinner=False)
def cargar_datos(ruta_csv: Path) -> pd.DataFrame:
    """
    Carga el archivo CSV usando encoding UTF-8.
    Se usa cache para mejorar el rendimiento del dashboard.
    """
    return pd.read_csv(ruta_csv, encoding="utf-8")


def validar_columnas(df: pd.DataFrame) -> None:
    """
    Verifica que el CSV contenga todas las columnas requeridas.
    Si falta alguna, detiene la ejecución de la aplicación.
    """
    columnas_faltantes = [col for col in REQUIRED_COLUMNS if col not in df.columns]

    if columnas_faltantes:
        st.error(
            "El archivo CSV no contiene todas las columnas requeridas. "
            f"Columnas faltantes: {', '.join(columnas_faltantes)}"
        )
        st.stop()


def limpiar_datos(df_original: pd.DataFrame) -> pd.DataFrame:
    """
    Aplica la misma lógica de limpieza usada en el análisis de Google Colab:
    - Redondeo a 2 decimales.
    - Eliminación de desempleados.
    - Eliminación de universitarios menores de 22 años.
    - Eliminación de trabajadores formales con ingreso menor a S/ 1130.
    - Eliminación de registros con 0 horas trabajadas por semana.
    """
    df = df_original.copy()

    # Redondear columnas numéricas a 2 decimales.
    df = df.round(2)

    # Eliminar registros con tipo de ocupación Desempleado.
    df = df[~(df["Tipo_Ocupacion"] == "Desempleado")]

    # Eliminar inconsistencias: edad menor a 22 con nivel universitario.
    df = df[~((df["Edad"] < 22) & (df["Nivel_Educativo"] == "Universitario"))]

    # Eliminar inconsistencias: trabajador formal con ingreso mensual menor a 1130.
    df = df[~((df["Tipo_Ocupacion"] == "Formal") & (df["Ingreso_Mensual"] < 1130))]

    # Eliminar registros con horas trabajadas igual a 0.
    df = df[df["Horas_Trabajadas_Semana"] != 0]

    return df.reset_index(drop=True)


def crear_variables_derivadas(df_limpio: pd.DataFrame) -> pd.DataFrame:
    """
    Crea variables calculadas:
    - Ingreso por hora trabajada.
    - Puntajes por educación, ocupación e ingreso.
    - Score total de rendimiento económico.
    - Clasificación final de rendimiento económico.
    """
    df = df_limpio.copy()

    df["Ingreso_por_hora_trabajada"] = (
        df["Ingreso_Mensual"] / (df["Horas_Trabajadas_Semana"] * 4)
    ).round(2)

    df["puntaje_educativos"] = df["Nivel_Educativo"].map(PUNTAJE_EDUCATIVO)
    df["puntaje_ocupaciones"] = df["Tipo_Ocupacion"].map(PUNTAJE_OCUPACION)

    q1_ingreso = df["Ingreso_Mensual"].quantile(0.25)
    q3_ingreso = df["Ingreso_Mensual"].quantile(0.75)

    def obtener_puntaje_ingreso(ingreso: float) -> int:
        if ingreso <= q1_ingreso:
            return 1
        if ingreso >= q3_ingreso:
            return 3
        return 2

    df["puntaje_ingreso"] = df["Ingreso_Mensual"].apply(obtener_puntaje_ingreso)

    df["Total_Rendimiento_Score"] = (
        df["puntaje_educativos"]
        + df["puntaje_ocupaciones"]
        + df["puntaje_ingreso"]
    )

    def clasificar_rendimiento(score: int) -> str:
        if score >= 9:
            return "Alto rendimiento económico"
        if score >= 6:
            return "Rendimiento medio"
        return "Bajo rendimiento"

    df["Rendimiento_Economico"] = df["Total_Rendimiento_Score"].apply(clasificar_rendimiento)
    df["Rendimiento_Economico"] = pd.Categorical(
        df["Rendimiento_Economico"],
        categories=ORDEN_RENDIMIENTO,
        ordered=True
    )

    return df


# ============================================================
# 5. FUNCIONES DE APOYO PARA EL DASHBOARD
# ============================================================
def formato_soles(valor: float) -> str:
    """Devuelve un valor numérico con formato de moneda peruana."""
    return f"S/ {valor:,.2f}"


def formato_porcentaje(valor: float) -> str:
    """Devuelve un valor numérico con formato porcentual."""
    return f"{valor:.2f}%"


def obtener_opciones_ordenadas(df: pd.DataFrame, columna: str) -> list:
    """Obtiene opciones únicas ordenadas, evitando valores nulos."""
    return sorted(df[columna].dropna().unique().tolist())


def filtro_multiselect(nombre: str, opciones: list) -> list:
    """
    Crea un multiselect en la barra lateral.
    Por defecto, selecciona todas las opciones disponibles.
    """
    return st.sidebar.multiselect(
        label=nombre,
        options=opciones,
        default=opciones
    )


def aplicar_filtros(df: pd.DataFrame) -> pd.DataFrame:
    """Aplica los filtros seleccionados en la barra lateral."""
    st.sidebar.markdown("## 🔎 Filtros")
    st.sidebar.caption("Selecciona una o varias opciones para explorar la información.")

    departamentos = filtro_multiselect(
        "Departamento",
        obtener_opciones_ordenadas(df, "Departamento")
    )

    sexos = filtro_multiselect(
        "Sexo",
        obtener_opciones_ordenadas(df, "Sexo")
    )

    zonas = filtro_multiselect(
        "Zona",
        obtener_opciones_ordenadas(df, "Zona")
    )

    niveles_educativos_disponibles = [
        nivel for nivel in ORDEN_NIVEL_EDUCATIVO
        if nivel in df["Nivel_Educativo"].dropna().unique().tolist()
    ]
    niveles_educativos = filtro_multiselect(
        "Nivel educativo",
        niveles_educativos_disponibles
    )

    tipos_ocupacion = filtro_multiselect(
        "Tipo de ocupación",
        obtener_opciones_ordenadas(df, "Tipo_Ocupacion")
    )

    estudios_adicionales = filtro_multiselect(
        "Tiene estudios adicionales",
        obtener_opciones_ordenadas(df, "Tiene_Estudios_Adicionales")
    )

    rendimientos_disponibles = [
        rendimiento for rendimiento in ORDEN_RENDIMIENTO
        if rendimiento in df["Rendimiento_Economico"].astype(str).unique().tolist()
    ]
    rendimientos = filtro_multiselect(
        "Rendimiento económico",
        rendimientos_disponibles
    )

    df_filtrado = df[
        df["Departamento"].isin(departamentos)
        & df["Sexo"].isin(sexos)
        & df["Zona"].isin(zonas)
        & df["Nivel_Educativo"].isin(niveles_educativos)
        & df["Tipo_Ocupacion"].isin(tipos_ocupacion)
        & df["Tiene_Estudios_Adicionales"].isin(estudios_adicionales)
        & df["Rendimiento_Economico"].astype(str).isin(rendimientos)
    ].copy()

    return df_filtrado


def mostrar_tarjeta_metrica(titulo: str, valor: str, ayuda: str = "") -> None:
    """Muestra una métrica con estilo de tarjeta."""
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{titulo}</div>
            <div class="metric-value">{valor}</div>
            <div class="metric-help">{ayuda}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def configurar_figura(fig):
    """Aplica configuración visual clara y legible a todos los gráficos Plotly."""
    fig.update_layout(
        template="plotly_white",
        height=430,
        margin=dict(l=30, r=30, t=70, b=45),
        legend_title_text="",
        font=dict(
            family="Arial",
            size=13,
            color="#0f172a"
        ),
        title=dict(
            font=dict(size=17, color="#0f172a"),
            x=0.0,
            xanchor="left"
        ),
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        hoverlabel=dict(
            bgcolor="#ffffff",
            font_size=13,
            font_color="#0f172a",
            bordercolor="#cbd5e1"
        )
    )

    fig.update_xaxes(
        title_font=dict(color="#0f172a", size=13),
        tickfont=dict(color="#334155", size=12),
        gridcolor="#e2e8f0",
        linecolor="#94a3b8",
        zerolinecolor="#cbd5e1"
    )

    fig.update_yaxes(
        title_font=dict(color="#0f172a", size=13),
        tickfont=dict(color="#334155", size=12),
        gridcolor="#e2e8f0",
        linecolor="#94a3b8",
        zerolinecolor="#cbd5e1"
    )

    return fig


def calcular_proporcion_estudios(df: pd.DataFrame, grupo: str) -> pd.DataFrame:
    """
    Calcula la proporción de personas con/sin estudios adicionales
    por una variable agrupadora como Zona o Departamento.
    """
    tabla = (
        pd.crosstab(
            df[grupo],
            df["Tiene_Estudios_Adicionales"],
            normalize="index"
        )
        .reset_index()
        .melt(
            id_vars=grupo,
            var_name="Tiene_Estudios_Adicionales",
            value_name="Proporcion"
        )
    )
    tabla["Proporcion_Porcentaje"] = tabla["Proporcion"] * 100
    return tabla


def calcular_ranking_departamentos(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el ranking de departamentos según la proporción de personas
    con alto rendimiento económico.
    """
    total_por_departamento = (
        df.groupby("Departamento")
        .size()
        .reset_index(name="Total_Personas")
    )

    alto_rendimiento = (
        df[df["Rendimiento_Economico"].astype(str) == "Alto rendimiento económico"]
        .groupby("Departamento")
        .size()
        .reset_index(name="Con_Alto_Rendimiento")
    )

    ranking = pd.merge(
        total_por_departamento,
        alto_rendimiento,
        on="Departamento",
        how="left"
    ).fillna(0)

    ranking["Con_Alto_Rendimiento"] = ranking["Con_Alto_Rendimiento"].astype(int)
    ranking["Proporcion_Alto_Rendimiento"] = (
        ranking["Con_Alto_Rendimiento"] / ranking["Total_Personas"] * 100
    ).round(2)

    ranking = ranking.sort_values(
        by="Proporcion_Alto_Rendimiento",
        ascending=False
    )

    return ranking


# ============================================================
# 6. CARGA Y PREPARACIÓN DE DATOS
# ============================================================
try:
    df_original = cargar_datos(DATA_PATH)
except FileNotFoundError:
    st.error(
        "No se encontró el archivo CSV. Verifica que exista en la ruta: "
        "data/Equipo5_EducacionRendimiento.csv"
    )
    st.stop()

validar_columnas(df_original)

df_limpio = limpiar_datos(df_original)
df = crear_variables_derivadas(df_limpio)
df_filtrado = aplicar_filtros(df)


# ============================================================
# 7. ENCABEZADO E INTRODUCCIÓN
# ============================================================
st.markdown(
    '<div class="main-title">Dashboard de Educación y Rendimiento Económico</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Análisis interactivo de la relación entre educación, ocupación, ingresos y rendimiento económico.</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="info-box">
        Este dashboard transforma el análisis realizado en Google Colab en una página web interactiva.
        Permite explorar cómo variables como el nivel educativo, el tipo de ocupación, la zona,
        el departamento y los estudios adicionales se relacionan con el ingreso mensual y la clasificación
        de rendimiento económico.
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 8. MÉTRICAS PRINCIPALES
# ============================================================
st.markdown('<div class="section-title">📌 Métricas principales</div>', unsafe_allow_html=True)

if df_filtrado.empty:
    st.warning("No hay registros disponibles con los filtros seleccionados. Ajusta los filtros para continuar.")
    st.stop()

registros_originales = len(df_original)
registros_limpios = len(df)
ingreso_promedio = df_filtrado["Ingreso_Mensual"].mean()
horas_promedio = df_filtrado["Horas_Trabajadas_Semana"].mean()
porcentaje_estudios_adicionales = (
    (df_filtrado["Tiene_Estudios_Adicionales"] == "Sí").mean() * 100
)
alto_rendimiento = (
    df_filtrado["Rendimiento_Economico"].astype(str) == "Alto rendimiento económico"
).sum()

col1, col2, col3 = st.columns(3)
with col1:
    mostrar_tarjeta_metrica(
        "Registros originales",
        f"{registros_originales:,}",
        "Cantidad inicial del CSV"
    )
with col2:
    mostrar_tarjeta_metrica(
        "Registros luego de limpieza",
        f"{registros_limpios:,}",
        "Datos válidos para el análisis"
    )
with col3:
    mostrar_tarjeta_metrica(
        "Ingreso mensual promedio",
        formato_soles(ingreso_promedio),
        "Según filtros aplicados"
    )

col4, col5, col6 = st.columns(3)
with col4:
    mostrar_tarjeta_metrica(
        "Horas trabajadas promedio",
        f"{horas_promedio:.2f}",
        "Horas por semana"
    )
with col5:
    mostrar_tarjeta_metrica(
        "Con estudios adicionales",
        formato_porcentaje(porcentaje_estudios_adicionales),
        "Proporción dentro del conjunto filtrado"
    )
with col6:
    mostrar_tarjeta_metrica(
        "Alto rendimiento económico",
        f"{alto_rendimiento:,}",
        "Personas clasificadas en el nivel alto"
    )


# ============================================================
# 9. TABLA INTERACTIVA
# ============================================================
st.markdown('<div class="section-title">🧾 Tabla interactiva de datos filtrados</div>', unsafe_allow_html=True)
st.caption(f"Mostrando {len(df_filtrado):,} registros según los filtros seleccionados.")

columnas_tabla = [
    "ID_Persona",
    "Edad",
    "Sexo",
    "Departamento",
    "Zona",
    "Nivel_Educativo",
    "Tipo_Ocupacion",
    "Horas_Trabajadas_Semana",
    "Ingreso_Mensual",
    "Ingreso_por_hora_trabajada",
    "Tiene_Estudios_Adicionales",
    "Total_Rendimiento_Score",
    "Rendimiento_Economico"
]

tabla_visual = df_filtrado[columnas_tabla].copy()

st.dataframe(
    tabla_visual.style.set_properties(
        **{
            "background-color": "#ffffff",
            "color": "#0f172a",
            "border-color": "#e2e8f0"
        }
    ).set_table_styles(
        [
            {
                "selector": "th",
                "props": [
                    ("background-color", "#f1f5f9"),
                    ("color", "#0f172a"),
                    ("font-weight", "700"),
                    ("border-color", "#cbd5e1")
                ]
            },
            {
                "selector": "td",
                "props": [
                    ("background-color", "#ffffff"),
                    ("color", "#0f172a"),
                    ("border-color", "#e2e8f0")
                ]
            }
        ]
    ),
    use_container_width=True,
    hide_index=True
)

# ============================================================
# 10. GRÁFICOS INTERACTIVOS
# ============================================================
st.markdown('<div class="section-title">📊 Visualizaciones interactivas</div>', unsafe_allow_html=True)

# 10.1 Ingreso promedio por nivel educativo
promedio_ingreso_educacion = (
    df_filtrado.groupby("Nivel_Educativo", as_index=False)["Ingreso_Mensual"]
    .mean()
)
promedio_ingreso_educacion["Nivel_Educativo"] = pd.Categorical(
    promedio_ingreso_educacion["Nivel_Educativo"],
    categories=ORDEN_NIVEL_EDUCATIVO,
    ordered=True
)
promedio_ingreso_educacion = promedio_ingreso_educacion.sort_values("Nivel_Educativo")

fig_ingreso_educacion = px.bar(
    promedio_ingreso_educacion,
    x="Nivel_Educativo",
    y="Ingreso_Mensual",
    text="Ingreso_Mensual",
    title="Ingreso promedio por nivel educativo",
    labels={
        "Nivel_Educativo": "Nivel educativo",
        "Ingreso_Mensual": "Ingreso mensual promedio (S/)"
    }
)
fig_ingreso_educacion.update_traces(texttemplate="S/ %{text:.2f}", textposition="outside")
st.plotly_chart(configurar_figura(fig_ingreso_educacion), use_container_width=True)

# 10.2 Distribución del ingreso mensual por tipo de ocupación
fig_distribucion_ingreso = px.histogram(
    df_filtrado,
    x="Ingreso_Mensual",
    color="Tipo_Ocupacion",
    nbins=30,
    marginal="box",
    title="Distribución del ingreso mensual por tipo de ocupación",
    labels={
        "Ingreso_Mensual": "Ingreso mensual (S/)",
        "count": "Cantidad de personas",
        "Tipo_Ocupacion": "Tipo de ocupación"
    }
)
fig_distribucion_ingreso.update_layout(bargap=0.05)
st.plotly_chart(configurar_figura(fig_distribucion_ingreso), use_container_width=True)

# 10.3 Relación entre horas trabajadas e ingreso mensual
fig_horas_ingreso = px.scatter(
    df_filtrado,
    x="Horas_Trabajadas_Semana",
    y="Ingreso_Mensual",
    color="Tipo_Ocupacion",
    size="Ingreso_por_hora_trabajada",
    hover_data=[
        "ID_Persona",
        "Departamento",
        "Zona",
        "Nivel_Educativo",
        "Ingreso_por_hora_trabajada",
        "Rendimiento_Economico"
    ],
    title="Relación entre horas trabajadas e ingreso mensual",
    labels={
        "Horas_Trabajadas_Semana": "Horas trabajadas por semana",
        "Ingreso_Mensual": "Ingreso mensual (S/)",
        "Tipo_Ocupacion": "Tipo de ocupación",
        "Ingreso_por_hora_trabajada": "Ingreso por hora trabajada"
    }
)
st.plotly_chart(configurar_figura(fig_horas_ingreso), use_container_width=True)

# 10.4 Proporción de personas con estudios adicionales según zona
proporcion_zona = calcular_proporcion_estudios(df_filtrado, "Zona")
fig_estudios_zona = px.bar(
    proporcion_zona,
    x="Zona",
    y="Proporcion",
    color="Tiene_Estudios_Adicionales",
    text="Proporcion_Porcentaje",
    barmode="stack",
    title="Proporción de personas con estudios adicionales según zona",
    labels={
        "Zona": "Zona",
        "Proporcion": "Proporción",
        "Tiene_Estudios_Adicionales": "Estudios adicionales"
    }
)
fig_estudios_zona.update_traces(texttemplate="%{text:.1f}%", textposition="inside")
fig_estudios_zona.update_yaxes(tickformat=".0%")
st.plotly_chart(configurar_figura(fig_estudios_zona), use_container_width=True)

# 10.5 Proporción de personas con estudios adicionales según departamento
proporcion_departamento = calcular_proporcion_estudios(df_filtrado, "Departamento")
fig_estudios_departamento = px.bar(
    proporcion_departamento,
    x="Departamento",
    y="Proporcion",
    color="Tiene_Estudios_Adicionales",
    text="Proporcion_Porcentaje",
    barmode="stack",
    title="Proporción de personas con estudios adicionales según departamento",
    labels={
        "Departamento": "Departamento",
        "Proporcion": "Proporción",
        "Tiene_Estudios_Adicionales": "Estudios adicionales"
    }
)
fig_estudios_departamento.update_traces(texttemplate="%{text:.1f}%", textposition="inside")
fig_estudios_departamento.update_yaxes(tickformat=".0%")
fig_estudios_departamento.update_xaxes(tickangle=-45)
st.plotly_chart(configurar_figura(fig_estudios_departamento), use_container_width=True)

# 10.6 Ranking de departamentos por proporción de alto rendimiento económico
ranking_departamentos = calcular_ranking_departamentos(df_filtrado)
fig_ranking_departamentos = px.bar(
    ranking_departamentos,
    x="Proporcion_Alto_Rendimiento",
    y="Departamento",
    text="Proporcion_Alto_Rendimiento",
    orientation="h",
    title="Ranking de departamentos por proporción de alto rendimiento económico",
    labels={
        "Proporcion_Alto_Rendimiento": "Alto rendimiento económico (%)",
        "Departamento": "Departamento"
    },
    hover_data=["Total_Personas", "Con_Alto_Rendimiento"]
)
fig_ranking_departamentos.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
fig_ranking_departamentos.update_layout(yaxis={"categoryorder": "total ascending"})
st.plotly_chart(configurar_figura(fig_ranking_departamentos), use_container_width=True)

# 10.7 Cantidad de personas por clasificación de rendimiento económico
conteo_rendimiento = (
    df_filtrado["Rendimiento_Economico"]
    .astype(str)
    .value_counts()
    .reindex(ORDEN_RENDIMIENTO)
    .fillna(0)
    .reset_index()
)
conteo_rendimiento.columns = ["Rendimiento_Economico", "Cantidad"]

fig_conteo_rendimiento = px.bar(
    conteo_rendimiento,
    x="Rendimiento_Economico",
    y="Cantidad",
    text="Cantidad",
    title="Cantidad de personas por clasificación de rendimiento económico",
    labels={
        "Rendimiento_Economico": "Clasificación de rendimiento económico",
        "Cantidad": "Cantidad de personas"
    }
)
fig_conteo_rendimiento.update_traces(texttemplate="%{text:.0f}", textposition="outside")
st.plotly_chart(configurar_figura(fig_conteo_rendimiento), use_container_width=True)


# ============================================================
# 11. CONCLUSIONES AUTOMÁTICAS
# ============================================================
st.markdown('<div class="section-title">🧠 Conclusiones automáticas</div>', unsafe_allow_html=True)

nivel_mayor_ingreso = promedio_ingreso_educacion.sort_values(
    "Ingreso_Mensual",
    ascending=False
).iloc[0]

tipo_ocupacion_mayor_ingreso = (
    df_filtrado.groupby("Tipo_Ocupacion", as_index=False)["Ingreso_Mensual"]
    .mean()
    .sort_values("Ingreso_Mensual", ascending=False)
    .iloc[0]
)

zona_estudios = calcular_proporcion_estudios(df_filtrado, "Zona")
zona_con_mayor_estudios = (
    zona_estudios[zona_estudios["Tiene_Estudios_Adicionales"] == "Sí"]
    .sort_values("Proporcion", ascending=False)
    .head(1)
)

if not zona_con_mayor_estudios.empty:
    zona_nombre = zona_con_mayor_estudios.iloc[0]["Zona"]
    zona_porcentaje = zona_con_mayor_estudios.iloc[0]["Proporcion_Porcentaje"]
else:
    zona_nombre = "No disponible"
    zona_porcentaje = 0

departamento_top = ranking_departamentos.iloc[0]

rendimiento_predominante = (
    df_filtrado["Rendimiento_Economico"]
    .astype(str)
    .value_counts()
    .idxmax()
)

st.markdown(
    f"""
    <div class="conclusion-box">
        <ul>
            <li>
                El nivel educativo con mayor ingreso mensual promedio es
                <b>{nivel_mayor_ingreso['Nivel_Educativo']}</b>, con un promedio de
                <b>{formato_soles(nivel_mayor_ingreso['Ingreso_Mensual'])}</b>.
            </li>
            <li>
                El tipo de ocupación con mayor ingreso mensual promedio es
                <b>{tipo_ocupacion_mayor_ingreso['Tipo_Ocupacion']}</b>, con
                <b>{formato_soles(tipo_ocupacion_mayor_ingreso['Ingreso_Mensual'])}</b>.
            </li>
            <li>
                La zona con mayor proporción de personas con estudios adicionales es
                <b>{zona_nombre}</b>, con aproximadamente
                <b>{zona_porcentaje:.2f}%</b>.
            </li>
            <li>
                El departamento con mayor proporción de alto rendimiento económico es
                <b>{departamento_top['Departamento']}</b>, con
                <b>{departamento_top['Proporcion_Alto_Rendimiento']:.2f}%</b> de personas en esta categoría.
            </li>
            <li>
                En el conjunto filtrado, la clasificación predominante es
                <b>{rendimiento_predominante}</b>.
            </li>
        </ul>
        <p>
            En conjunto, los resultados permiten observar la relación entre educación,
            formalidad laboral, ingresos y rendimiento económico. Esta información puede servir
            como base para análisis académicos, toma de decisiones sociales o propuestas de mejora
            vinculadas a empleabilidad y formación educativa.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 12. PIE DE PÁGINA
# ============================================================
st.markdown("---")
st.caption(
    "Proyecto desarrollado con Python, Pandas, Plotly y Streamlit. "
    "Dashboard académico para análisis de educación y rendimiento económico."
)
