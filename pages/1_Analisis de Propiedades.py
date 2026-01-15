import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import matplotlib.pyplot as plt
from streamlit_dynamic_filters import DynamicFilters

# 1. Configuración de página
st.set_page_config(
    page_title="Tasador IA",
    page_icon=":house:",
    layout="wide"
)

st.title(":chart_with_upwards_trend: Análisis de Propiedades en Seattle")

try:
    df = pd.read_csv('data/house_prices_model_2.csv')
except FileNotFoundError:
    st.error("El archivo 'house_prices_model_2.csv' no se encuentra.")
    st.stop()

# 2. Filtros dinamicos

# Creamos el formulario de filtros
with st.expander("Filtros", expanded=False):
    col1, col2 = st.columns(2)
    
    with col1:
        # 1. Sliders para los rangos de variables continuas
        # Usamos (min, max) como valor por defecto para seleccionar todo el rango al inicio
        rango_precio = st.slider(
            "Rango de Precio (USD)",
            min_value=0, # Fija el piso en 0 para tener libertad total
            max_value=int(df['price'].max()),
            value=(int(df['price'].min()), int(df['price'].max())),
            step=1000
        )
        
        rango_mts = st.slider(
            "Metros Cuadrados (Totales)",
            min_value=0,
            max_value=int(df['sqmt_living'].max()),
            value=(int(df['sqmt_living'].min()), int(df['sqmt_living'].max())),
            step=100
        )
        
        rango_yr = st.slider(
            "Año de Construcción",
            min_value=int(df['yr_built'].min()),
            max_value=int(df['yr_built'].max()),
            value=(int(df['yr_built'].min()), int(df['yr_built'].max()))
        )

    with col2:
        # 2. Seleccion de variables categóricas (multiple)
        # Convertimos a lista para evitar errores de tipo
        opciones_grade = sorted(df['grade'].unique())
        sel_grade = st.multiselect(
            "Calidad de Construcción (Grade)",
            options=opciones_grade,
            default=opciones_grade # Selecciona todos por defecto
        )
        
        opciones_view = sorted(df['view'].unique())
        sel_view = st.multiselect(
            "Vista (0-4)",
            options=opciones_view,
            default=opciones_view
        )

# --- Logica de filtrado ---
mask = (
    (df['price'].between(rango_precio[0], rango_precio[1])) &
    (df['sqmt_living'].between(rango_mts[0], rango_mts[1])) &
    (df['yr_built'].between(rango_yr[0], rango_yr[1])) &
    (df['grade'].isin(sel_grade)) &
    (df['view'].isin(sel_view))
)
df_filtrado = df[mask] # Guardamos el DataFrame filtrado

# --- Validacion ---
if df_filtrado.empty:
    st.warning(":warning: No hay propiedades con estos filtros. Intenta ampliar el rango.")
    st.stop() # Detiene la ejecución para no dar error en las gráficas

# --- 3. Estadisticas ---

# Mapa de propiedades
st.subheader("Mapa de Propiedades")
#st.map(df_filtrado.rename(columns={'long': 'lon'}))

fig1 = px.scatter_mapbox(
    df_filtrado,
    lat="lat",
    lon="long",
    color="price", # Pinta los puntos según precio
    color_continuous_scale=px.colors.cyclical.IceFire,
    zoom=10,
    mapbox_style="open-street-map",
    hover_data={
        "lat": False,  # Ocultamos latitud
        "long": False, # Ocultamos longitud
        "sqmt_living": True, # Mostramos metros
        "grade": True # Mostramos calidad
    },
    labels={ # Renombramos las variables para que se lean bien
        "price": "Precio", 
        "sqmt_living": "Metros M2",
        "grade": "Calidad"
    }
)
fig1.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
st.plotly_chart(fig1, use_container_width=True)

# Gráfico de linea de construccion a lo largo de los años
st.subheader("Construcciones a lo largo de los años")
construcciones_ano = df_filtrado['yr_built'].value_counts().sort_index()
fig2 = px.line(
    x=construcciones_ano.index,
    y=construcciones_ano.values,
    labels={'x': 'Año de Construcción', 'y': 'Número de Casas'}
)
fig2.update_traces(
    hovertemplate='Año: %{x}<br>Casas Construidas: %{y}<extra></extra>'
)
st.plotly_chart(fig2, use_container_width=True)

# Histograma de precios
st.subheader("Distribución de Precios de las Propiedades")
fig3 = px.histogram(
    df_filtrado,
    x='price',
    nbins=50,
    labels={'price': 'Precio (USD)'}
)
fig3.update_traces(
    hovertemplate='Rango de Precio: %{x}<br>Cantidad de Casas: %{y}<extra></extra>'
)
st.plotly_chart(fig3, use_container_width=True)

# Histograma de metros cuadrados
st.subheader("Distribución de Metros Cuadrados de las Propiedades")
fig4 = px.histogram(
    df_filtrado, 
    x="sqmt_living",
    color_discrete_sequence=['#3366CC'],
    labels={'sqmt_living': 'Metros Cuadrados'}
)
fig4.update_layout(bargap=0.1) 
fig4.update_traces(
    hovertemplate='Tamaño: %{x} m2<br>Frecuencia: %{y}<extra></extra>'
)
st.plotly_chart(fig4, use_container_width=True)

# Scatter de densidad precio vs metros cuadrados
st.subheader("Mapa de Densidad (Precio vs Metros Cuadrados)")
fig5 = px.density_heatmap(
    df_filtrado, 
    x="sqmt_living", 
    y="price", 
    nbinsx=20, 
    nbinsy=20, 
    color_continuous_scale="Viridis",
    labels={'sqmt_living': 'Metros Cuadrados', 'price': 'Precio (USD)', 'color': 'Cantidad'},
    text_auto=True # Muestra el conteo en cada celda
)
fig5.update_traces(
    hovertemplate='M2: %{x}<br>Precio: %{y}<br>Cantidad: %{z} propiedades<extra></extra>' # z es el conteo
)
st.plotly_chart(fig5, use_container_width=True)

# Grafica de barras de grade
st.subheader("Ranking de Calidad de Construcciones")
df_counts = df_filtrado['grade'].value_counts().sort_index().reset_index()
df_counts.columns = ['grade', 'count']
fig6 = px.bar(
    df_counts,
    x='grade',  
    y='count',
    text='count',
    color='count',
    color_continuous_scale='Viridis',
    labels={'grade': 'Calidad (Grado)', 'count': 'Total de Casas'}
)
fig6.update_layout(xaxis_type='category') # Trata los números como categorías fijas
fig6.update_traces(
    hovertemplate='Calidad: Grado %{x}<br>Total: %{y} casas<extra></extra>'
)
st.plotly_chart(fig6, use_container_width=True)