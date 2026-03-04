import pandas as pd
import numpy as np


data = {
    'id': [1, 2, 2, 3, 4, 5, 6], 
    'nombre': ['Matias', 'Ana', 'Ana', 'Rocio', '  Luis  ', np.nan, 'Pedro'], 
    'fecha': ['2023-01-01', '01/05/2023', '2023-01-01', '32-12-2023', '2023.06.15', '2023-08-20', 'ayer'], 
    'edad': [21, 25, 25, 30, 250, 22, np.nan], 
    'ciudad': ['Concepcion', 'Los Angeles', 'Los Angeles', 'Santiago', 'Conce', 'Valdivia', 'CONCEPCION'] 
}

df = pd.DataFrame(data)
df.to_csv('data/datos_sucios.csv', index=False)

print("Archivo 'datos_sucios.csv' creado con éxito en la carpeta data")

