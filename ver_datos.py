import pandas as pd
import glob

archivos = glob.glob("*.csv")
for archivo in archivos:
    print(f"\n{'='*60}")
    print(f"ARCHIVO: {archivo}")
    print(f"{'='*60}")
    try:
        df = pd.read_csv(archivo)
        print(f"Columnas: {list(df.columns)}")
        print(f"Filas: {len(df)}")
        print(f"\nPrimeras 2 filas:")
        print(df.head(2))
    except Exception as e:
        print(f"Error: {e}")