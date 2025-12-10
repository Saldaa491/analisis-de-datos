"""
Análisis de lanzamientos de SpaceX usando su API pública
"""

import requests
import pandas as pd
import matplotlib.pyplot as plt

# 1. Consumir la API pública de SpaceX
URL = "https://api.spacexdata.com/v4/launches"

response = requests.get(URL, timeout=10)

# Validar respuesta
if response.status_code != 200:
    raise ValueError(f"Error al consumir API: {response.status_code}")

# 2. Convertir respuesta a JSON
data = response.json()

# 3. Convertir datos en un DataFrame
df = pd.DataFrame(data)

# 4. Seleccionar columnas importantes
df_clean = df[["name", "date_utc", "success", "details"]].copy()

# 5. Convertir la fecha al formato correcto
df_clean["date_utc"] = pd.to_datetime(df_clean["date_utc"])

# 6. Crear columna con el año 
df_clean["year"] = df_clean["date_utc"].dt.year

# 7. Mostrar primeros registros
print("\nPrimeros registros procesados:")
print(df_clean.head())

# 8. Contar lanzamientos por año
launches_per_year = df_clean.groupby("year").size()

print("\nLanzamientos por año:")
print(launches_per_year)

# 9. Graficar resultados
plt.figure(figsize=(10, 5))
launches_per_year.plot(kind="bar")
plt.title("Lanzamientos de SpaceX por Año")
plt.xlabel("Año")
plt.ylabel("Número de lanzamientos")
plt.tight_layout()
plt.show()
