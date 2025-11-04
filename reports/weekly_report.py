import pandas as pd
from datetime import datetime, timedelta

# Load sales data from CSV file
df = pd.read_csv('../data/ventas.csv', sep=';', encoding='utf-8')
# Clean column names and convert date format
df.columns = df.columns.str.strip()
df['fecha'] = pd.to_datetime(df['fecha'],format='%d-%m-%Y')

# Define the date range for the last week
hoy = datetime.today()
inicio_semana = hoy - timedelta(days=7)

#Filter sales for the last week
ventas_semana = df[(df['fecha'] >= inicio_semana)]

# --- Weekly Sales Report ---
if ventas_semana.empty:
  reporte = "No hubo ventas en la última semana."
else:
  top_productos = ventas_semana.groupby('producto')['cantidad'].sum().nlargest(3)
  top_categoria = ventas_semana.groupby('categoria')['cantidad'].sum().idxmax()

  reporte = "📊 **Reporte de Ventas Semanal**\n"
  reporte += f"\n🗓️ Período: {inicio_semana.strftime('%d-%m-%Y')} - {hoy.strftime('%d-%m-%Y')}\n\n"
  reporte += "🏆 **Top 3 Productos Más Vendidos:**\n"
  for i, (producto, cantidad) in enumerate(top_productos.items(), 1):
      reporte += f"{i}. {producto} - {int(cantidad)} unidades\n"
      reporte += f"\n📦 **Categoría con Más Ventas:** {top_categoria}\n"

#Save report to file
with open('../outputs/reporte_semanal.txt', 'w', encoding='utf-8') as f:
    f.write(reporte)

print("✅ Reporte semanal generado: reporte_semanal.txt")


'''
Change for moth sales
#Filter for month and year(ej:june 2024)
mes_deseado = 6
año_deseado = 2024

ventas_semana = df[(df['fecha'].dt.month == mes_deseado) & (df['fecha'].dt.year == año_deseado)]

reporte = f"📊 **REPORTE MENSUAL DE VENTAS – {mes_deseado}/{año_deseado}**\n\n"

with open(f'../outputs/reporte_{año_deseado}_{mes_deseado:02d}.txt', 'w', encoding='utf-8') as f:
    f.write(reporte)

print(f"✅ Reporte mensual generado para {mes_deseado}/{año_deseado}")
'''
