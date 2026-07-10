import os
import pandas as pd

def ejecutar_etl_ferreteria():
    print("--- 1. LEYENDO DATA DE LA FERRETERÍA (1,000+ REGISTROS) ---")
    archivo_csv = "C:\\ProyectosETL\\ferreteria_data_sucia_1000.csv"
    archivo_salida_excel = "C:\\ProyectosETL\\reporte_ferreteria_limpio.xlsx"
    
    if not os.path.exists(archivo_csv):
        raise FileNotFoundError(f"Coloca el archivo descargado en: {archivo_csv}")
        
    df = pd.read_csv(archivo_csv, encoding='utf-8')
    print(f"-> Registros iniciales cargados: {len(df)}")

    print("\n--- 2. TRANSFORMANDO Y APLICANDO REGLAS DE CALIDAD ---")
    
    # Regla 1: Eliminar registros duplicados exactos
    antes_dupl = len(df)
    df = df.drop_duplicates()
    print(f"   [Limpieza] Se eliminaron {antes_dupl - len(df)} filas duplicadas.")
    
    # Regla 2: Limpieza de texto en el Producto (Quitar espacios vacíos y estandarizar mayúsculas)
    df['Producto'] = df['Producto'].astype(str).str.strip().str.title()
    df['Categoria'] = df['Categoria'].astype(str).str.strip()
    
    # Regla 3: Estandarizar Fechas (Formatos mixtos se unifican. Errores se vuelven NaT)
    df['Fecha'] = pd.to_datetime(df['Fecha'], errors='coerce')
    # Descartar registros que se quedaron sin fecha válida
    df = df.dropna(subset=['Fecha'])
    
    # Regla 4: Corregir Precios (Convertir a número, pasar negativos a absolutos/positivos y rellenar vacíos)
    df['Precio_Unitario'] = pd.to_numeric(df['Precio_Unitario'], errors='coerce')
    df['Precio_Unitario'] = df['Precio_Unitario'].abs() # revierte los signos negativos -31.6 -> 31.6
    df['Precio_Unitario'] = df['Precio_Unitario'].fillna(0.0)
    
    # Regla 5: Corregir Cantidades (Forzar a entero, quitar nulos y filtrar filas con cantidad mayor a 0)
    df['Cantidad'] = pd.to_numeric(df['Cantidad'], errors='coerce').fillna(0).astype(int)
    df = df[df['Cantidad'] > 0] # Nos quedamos solo con las ventas reales mayores a cero
    
    # Regla 6: Columna Calculada (Métricas de negocio)
    df['Total_Venta'] = round(df['Precio_Unitario'] * df['Cantidad'], 2)
    
    print(f"-> Registros limpios listos para reporte: {len(df)}")

    print("\n--- 3. EXPORTANDO SALIDA DE CALIDAD A EXCEL ---")
    # Guardamos en Excel de forma ordenada
    df.to_excel(archivo_salida_excel, index=False, sheet_name="Data Ventas Limpias")
    print(f"¡Éxito absoluto! Reporte generado en: {archivo_salida_excel}")

if __name__ == "__main__":
    ejecutar_etl_ferreteria()