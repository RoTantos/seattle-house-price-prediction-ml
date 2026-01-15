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

# 2. Título y Descripción
st.title(":house: Bienvenido al Tasador Inteligente")
st.markdown("""
    Este es un proyecto personal que facilita la tasacion de propiedades inmobiliarias en Seattle utilizando técnicas de **Ciencia de Datos** e **Inteligencia Artificial**.
    Esta aplicación utiliza el modelo de prediccion **Random Forest** para estimar el valor de mercado de propiedades inmobiliarias.
                
    Toda la informacion utilizada fue obtenida de un dataset publico de Kaggle que contiene datos historicos de ventas en Seattle.
    Para visitar el dataset original, haz click [aquí](https://www.kaggle.com/datasets/alyelbadry/house-pricing-dataset).
    
    ### ¿Qué puedes hacer aquí?
    - **Análisis de Datos:** Explora mapas interactivos y estadísticas del mercado dentro de Seattle.
    - **Modelo de Predicción:** Ingresa las características de una casa y obtén una tasación instantánea.
            
    Este proyecto ha sido desarrollado con fines estrictamente educativos y académicos.
    """)