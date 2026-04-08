import pandas as pd

archivo_entrada = 'superstore.csv'
archivo_salida = 'data_raw.csv'

try:
    print("Leyendo archivo CSV...")

    # Leer con encoding tolerante
    df = pd.read_csv(archivo_entrada, encoding='latin-1')

    # Limpiar nombres de columnas (espacios)
    df.columns = df.columns.str.strip()

    # Guardar copia intermedia
    df.to_csv(archivo_salida, index=False)

    print(f"Archivo leído correctamente. Filas: {len(df)}")
    print(f"Columnas: {list(df.columns)}")
    print(f"Guardado como {archivo_salida}")

except Exception as e:
    print(f"Error en READ: {e}")
    raise