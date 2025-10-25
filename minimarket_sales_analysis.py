import pandas as pd

# Load sales data from CSV file
df =pd.read_csv('ventas.csv', sep=';', encoding='utf-8')

# Clean column names and convert date format
df.columns = df.columns.str.strip()

df['fecha'] = pd.to_datetime(df['fecha'])

print(df.head())


# --- Analyze exploratory data ---

# Group by product to find top sellers
print("\nTop 5 productos más vendidos:")
top_productos = df.groupby('producto')['cantidad'].sum().sort_values(ascending=False).head(5)
print(top_productos.to_string())

print("\nVentas por categoría:")
ventas_categoria = df.groupby('categoria')['cantidad'].sum().sort_values(ascending=False)
print(ventas_categoria.to_string())

print("\Meses con más ventas:")
df['mes'] = df['fecha'].dt.month
ventas_por_mes = df.groupby('mes')['cantidad'].sum().sort_index()
print(ventas_por_mes.to_string())