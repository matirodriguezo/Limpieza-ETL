import pandas as pd
import numpy as np
from datetime import datetime

def limpiar_datos(archivo_entrada, archivo_salida):
    df = pd.read_csv(archivo_entrada)
    reporte = [] 
    reporte.append(f"INICIO DE LIMPIEZA: {datetime.now()}")

    antes = len(df)
    df = df.drop_duplicates()
    despues = len(df)
    reporte.append(f"- Se eliminaron {antes - despues} filas duplicadas.")

    df['nombre'] = df['nombre'].str.strip()
    df['ciudad'] = df['ciudad'].str.strip().str.title()
    reporte.append("- Espacios eliminados y nombres de ciudades normalizados.")


    df['fecha'] = pd.to_datetime(df['fecha'], errors='coerce')
    reporte.append("- Fechas estandarizadas a formato AAAA-MM-DD.")


    Q1 = df['edad'].quantile(0.25)
    Q3 = df['edad'].quantile(0.75)
    IQR = Q3 - Q1
    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR

    outliers = df[(df['edad'] < limite_inferior) | (df['edad'] > limite_superior)]
    df.loc[(df['edad'] < limite_inferior) | (df['edad'] > limite_superior), 'edad'] = np.nan
    reporte.append(f"- Se detectaron y anularon {len(outliers)} valores atípicos en edad.")


    df['nombre'] = df['nombre'].fillna("Anonimo")
    df['edad'] = df['edad'].fillna(df['edad'].mean())
    reporte.append("- Valores nulos completados (imputación).")


    df.to_csv(archivo_salida, index=False)
    

    with open('logs/reporte_limpieza.txt', 'w') as f:
        for linea in reporte:
            f.write(linea + "\n")
    
    print("Proceso completado: Revisa la carpeta data y logs.")

if __name__ == "__main__":
    limpiar_datos('data/datos_sucios.csv', 'data/datos_limpios.csv')