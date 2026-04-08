import pandas as pd

archivo_entrada = 'data_raw.csv'
archivo_salida = 'data_transform.csv'

try:
    print("Transformando datos...")

    # Leer archivo
    df = pd.read_csv(archivo_entrada)

    # =========================
    # 1. LIMPIEZA DE COLUMNAS
    # =========================
    df.columns = df.columns.str.strip()

    # Eliminar columnas con caracteres raros (encoding dañado)
    df = df.loc[:, df.columns.map(lambda x: x.isascii())]

    print(f"Columnas después de limpieza: {list(df.columns)}")

    # =========================
    # 2. CONVERSIÓN DE TIPOS
    # =========================

    # Fechas
    if 'Order.Date' in df.columns:
        df['Order.Date'] = pd.to_datetime(df['Order.Date'], errors='coerce')

    if 'Ship.Date' in df.columns:
        df['Ship.Date'] = pd.to_datetime(df['Ship.Date'], errors='coerce')

    # Numéricos
    columnas_numericas = [
        'Sales', 'Profit', 'Quantity', 'Discount',
        'Shipping.Cost', 'Year', 'weeknum'
    ]

    for col in columnas_numericas:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # =========================
    # 3. LIMPIEZA DE DATOS
    # =========================

    # Eliminar ventas inválidas
    if 'Sales' in df.columns:
        df = df[df['Sales'] > 0]

    # Eliminar nulos en columnas importantes
    columnas_clave = ['Customer.Name', 'Product.Name', 'Sales', 'Profit']
    columnas_existentes = [col for col in columnas_clave if col in df.columns]

    if columnas_existentes:
        df = df.dropna(subset=columnas_existentes)

    # =========================
    # 4. CREACIÓN DE KPI
    # =========================
    if 'Profit' in df.columns and 'Sales' in df.columns:
        df['Margen'] = df['Profit'] / df['Sales']

    # =========================
    # 5. ORDENAMIENTO (CLAVE)
    # =========================
    if 'Sales' in df.columns and 'Profit' in df.columns:
        df = df.sort_values(by=['Sales', 'Profit'], ascending=[False, False])

    # =========================
    # 6. FINAL
    # =========================
    df = df.reset_index(drop=True)

    df.to_csv(archivo_salida, index=False)

    print("Transformación completada correctamente.")
    print(f"Filas finales: {len(df)}")
    print(f"Columnas finales: {list(df.columns)}")

    # Mostrar top 5 (útil en Jenkins logs)
    if 'Sales' in df.columns and 'Profit' in df.columns:
        print("\nTop 5 registros por ventas:")
        print(df[['Sales', 'Profit']].head())

except Exception as e:
    print(f"Error en TRANSFORM: {e}")
    raise