import pandas as pd
import random

# Definición de las columnas que pide tu código
columnas = ["producto", "modelo", "color", "talla", "stock", "p_compra", "p_venta"]

# Datos de ejemplo para generar combinaciones
prendas = ["Bra", "Panty", "Body", "Baby-doll", "Pijama", "Bata", "Corset"]
modelos = ["Encaje-V", "Classic-Cotton", "Silk-Soft", "Sport-Plus", "Midnight", "Elegance", "Basic-Daily"]
colores = ["Negro", "Blanco", "Rojo", "Azul Marino", "Palo de Rosa", "Beige", "Gris"]
tallas = ["CH", "M", "G", "XG", "32B", "34B", "36B"]

data = []

# Generamos 70 registros
for _ in range(70):
    prod = random.choice(prendas)
    mod = f"{random.choice(modelos)}-{random.randint(100, 999)}"
    col = random.choice(colores)
    tal = random.choice(tallas)
    stk = random.randint(5, 50)
    pc = round(random.uniform(100.0, 450.0), 2)
    pv = round(pc * 1.6, 2) # Margen de ganancia sugerido del 60%
    
    data.append([prod, mod, col, tal, stk, pc, pv])

# Crear DataFrame y exportar
df_generado = pd.DataFrame(data, columns=columnas)
df_generado.to_excel("inventario_70_registros.xlsx", index=False)

print("✅ Archivo 'inventario_70_registros.xlsx' generado con éxito.")