import pandas as pd

# Load sales data from CSV file
df = pd.read_csv('../data/ventas.csv', sep=';', encoding='utf-8')

# Clean column names (removes trailing spaces like in 'cantidad ')
df.columns = df.columns.str.strip()

# Convert date with specific format
df['fecha'] = pd.to_datetime(df['fecha'], format='%d-%m-%Y')

# Exploratory analysis
print("📊 Top 5 productos más vendidos:")
top_productos = df.groupby('producto')['cantidad'].sum().nlargest(5)
print(top_productos.to_string())

print("\n📦 Ventas por categoría:")
ventas_categoria = df.groupby('categoria')['cantidad'].sum().sort_values(ascending=False)
print(ventas_categoria.to_string())

print("\n📈 Ventas por mes:")
df['mes'] = df['fecha'].dt.month
ventas_por_mes = df.groupby('mes')['cantidad'].sum().sort_index()
print(ventas_por_mes.to_string())