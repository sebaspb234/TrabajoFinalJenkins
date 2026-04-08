import pandas as pd

archivo_entrada = 'data_transform.csv'
archivo_salida = 'reporte_ventas.xlsx'

try:
    print("Exportando a Excel...")

    df = pd.read_csv(archivo_entrada)

    # Exportar a Excel
    df.to_excel(archivo_salida, index=False)

    print(f"Exportación exitosa: {archivo_salida}")

except Exception as e:
    print(f"Error en EXPORT: {e}")
    raise