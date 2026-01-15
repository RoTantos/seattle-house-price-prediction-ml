import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px

# 1. Configuración de página
st.set_page_config(
    page_title="Tasador IA",
    page_icon=":house:",
    layout="wide"
)

st.title(":dollar: Predicción de Precios Inmobiliarios")
st.write("Ingresa las características de la propiedad para obtener una tasación estimada por IA.")

# 2. Carga del Modelo 
@st.cache_resource
def load_model():
    try:
        return joblib.load('models/modelo_random_forest_2.pkl') # Debe estar en la carpeta del proyecto
    except FileNotFoundError:
        return None

model = load_model()

if model is None:
    st.error("⚠️ Error: No se encontró el archivo 'modelo_random_forest_2.pkl'. Asegúrate de que esté en la misma carpeta.")

# 3. Columnas de Input
st.subheader("Características de la Propiedad")
col1, col2 = st.columns(2)

with col1:
    sqft_living = st.number_input("Metros Cuadrados Totales (sqmt)", min_value=30, max_value=1000, value=100)
    sqft_living15 = st.number_input("Promedio M^2 Vecinos (sqmt)", min_value=30, max_value=1000, value=100)
    grade = st.slider("Calidad de Construcción", 1, 13, 7)
    yr_built = st.number_input("Año de Construcción", max_value=2026, value=1990)

with col2:
    lat = st.number_input("Latitud", value=47.6062, format="%.4f")
    long = st.number_input("Longitud", value=-122.3321, format="%.4f")
    view = st.slider("¿Tiene buena vista? (0=No, 4=Increíble)", 0, 4, 0)
    
# 4. Botón de Predicción
if st.button("💰 Calcular Precio Estimado"):
           
    # Dataframe con los datos de entrada para el modelo (mismo orden que en el entrenamiento)
    input_data = pd.DataFrame({
        'lat': [lat],
        'long': [long],
        'sqmt_living': [sqft_living],
        'grade': [grade],
        'yr_built': [yr_built],
        'view': [view],
        'sqmt_living15': [sqft_living15]
    })
        
    # Predecir
    try:
        # El modelo devuelve el logaritmo del precio
        pred_log = model.predict(input_data)[0]
              
        # Invertimos el logaritmo para ver dolares reales
        precio_real = np.expm1(pred_log)
           
        # Definir rango de error (usando tu MAPE = 13.09%)
        margen = 0.1309
        min_val = precio_real * (1 - margen)
        max_val = precio_real * (1 + margen)

        # Mostrar Resultados
        st.success(f"Precio Estimado: USD {precio_real:,.0f}")
        st.info(f"Rango de Mercado Sugerido: USD {min_val:,.0f} - USD {max_val:,.0f}")
                
    except Exception as e:
        st.error(f"Error en la predicción: {e}")