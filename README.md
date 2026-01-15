# seattle-house-price-prediction

## Descripción del Proyecto

Este proyecto personal aborda el problema de la tasación inmobiliaria en Seatlle mediante el análisis de datos históricos y la implementación de un modelo de regresión. La aplicación permite a los usuarios:
1.  **Explorar Datos:** Visualizar tendencias de mercado, mapas de calor y distribución de precios.
2.  **Tasar Propiedades:** Utilizar un modelo de Random Forest entrenado para estimar el valor de una casa basado en sus características.

Este proyecto ha sido desarrollado con fines **estrictamente educativos y académicos**.

## Funcionalidades Clave

### Análisis Exploratorio de Datos (EDA)
Visualizaciones dinámicas construidas con **Plotly**:
* **Mapa Geoespacial:** Ubicación de propiedades con tooltips detallados.
* **Tendencias Históricas:** Evolución de construcciones por año.
* **Distribución de Precios:** Histogramas y análisis de densidad (Precio vs. M²).
* **Ranking de Calidad:** Análisis basado en el "Grade" (grado) de construcción.

### Predicctor de Precios (ML)
* Interfaz de usuario para ingresar características de la vivienda.
* Predicción en tiempo real utilizando un modelo RandomForestRegressor.

## Tecnologías Utilizadas

* **Lenguaje:** Python
* **Frontend:** Streamlit
* **Manipulación de Datos:** Pandas, NumPy
* **Visualización:** Plotly Express
* **Machine Learning:** Scikit-learn (Random Forest)
* **Serialización:** Joblib

## Sobre el Modelo

El modelo seleccionado surgió luego de comparar distintas alternativas, cuyo analisis se basó en Permutation Importance para reducir la dimensionalidad del dataset original y mejorar la rapidez en respuesta. De esa forma, solo 7 variables se tomaron del dataset original, siendo las mismas las más influyentes, sin sacrificar significativamente la precisión (R²).

## Uso Local
### 1. Entorno virtual
<pre>
python -m venv venv
# En Windows:
venv\Scripts\activate
# En Mac/Linux:
source venv/bin/activate
</pre>

### 2. Dependencias
<pre>
pip install -r requirements.txt
</pre>

### 3. Ejecuccion
<pre>
streamlit run Home.py
</pre>

