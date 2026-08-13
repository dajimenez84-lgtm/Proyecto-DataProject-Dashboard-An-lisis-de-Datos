import os
import numpy as np
import pandas as pd

# Fijar semilla para reproducibilidad absoluta
np.random.seed(42)

# 1. Definir número de pedidos únicos (2500 pedidos para 2 años: 2023-2024)
n_pedidos = 2500
order_ids = [i for i in range(10001, 10001 + n_pedidos)]

# Rango de fechas: 2023 y 2024 enteros
fechas_base = pd.date_range(
    start="2023-01-01", end="2024-12-31", periods=n_pedidos
)

# CLIENTES RECURRENTES: Reducimos el rango a 400 clientes únicos para que se repitan
# Así habrá clientes con múltiples pedidos (Ideal para análisis LTV y frecuencia)
clientes_unicos_pool = [f"CLI-{i:04d}" for i in range(1, 401)]
clientes_base = np.random.choice(clientes_unicos_pool, size=n_pedidos)

paises = ["Alemania", "Francia", "España", "Italia", "Reino Unido", "Países Bajos"]
pesos_paises = [0.28, 0.22, 0.15, 0.12, 0.13, 0.10]
paises_base = np.random.choice(paises, size=n_pedidos, p=pesos_paises)

segmentos = ["Particular", "Empresa", "Mayorista"]
segmentos_base = np.random.choice(segmentos, size=n_pedidos, p=[0.65, 0.25, 0.10])

# Rangos de edad (20 a 55 años) y género
rangos_edad_lista = ["20-25", "26-30", "31-35", "36-40", "41-45", "46-50", "51-55"]
edades_base = np.random.choice(rangos_edad_lista, size=n_pedidos)

generos_lista = ["Masculino", "Femenino", "Prefiere no decirlo"]
pesos_generos = [0.48, 0.47, 0.05]
generos_base = np.random.choice(
    generos_lista, size=n_pedidos, p=pesos_generos
)

# 2. Catálogo ultra-realista (Nombre, Precio Mín, Precio Máx)
catalogo = {
    "Electrónica": [
        ("Auriculares Inalámbricos Pro", 80.0, 250.0),
        ("Smartwatch Deportivo", 120.0, 400.0),
        ("Tablet 10.9 pulgadas", 250.0, 650.0),
        ("Portátil Ultrabook i7", 800.0, 1499.0),
        ("Smartphone Gama Media-Alta", 400.0, 950.0),
    ],
    "Moda": [
        ("Zapatillas Urbanas de Marca", 60.0, 140.0),
        ("Chaqueta Cortavientos", 50.0, 120.0),
        ("Mochila de Viaje Antirrobo", 40.0, 90.0),
        ("Abrigo de Invierno Casual", 90.0, 220.0),
        ("Camiseta Básica Algodón (Pack)", 18.0, 45.0),
    ],
    "Oficina en casa": [
        ("Silla Ergonómica Ejecutiva", 180.0, 480.0),
        ("Escritorio Elevable Motorizado", 250.0, 600.0),
        ("Monitor Curvo 27 pulgadas", 200.0, 450.0),
        ("Lámpara LED Articulada", 25.0, 65.0),
        ("Alfombrilla de Escritorio XL", 15.0, 35.0),
    ],
    "Deportes": [
        ("Bicicleta Estática / Spinning", 220.0, 550.0),
        ("Zapatillas de Running", 70.0, 180.0),
        ("Set de Mancuernas Ajustables", 80.0, 200.0),
        ("Pala de Pádel Carbono", 90.0, 260.0),
        ("Botella Térmica Deportiva", 18.0, 40.0),
    ],
}

pesos_categorias = [0.28, 0.27, 0.25, 0.20]
categorias_nombres = list(catalogo.keys())

registros_finales = []

# Probabilidades para artículos por pedido (de 1 a 11)
posibles_articulos = list(range(1, 12))
pesos_articulos_pedido = [
    0.35,
    0.25,
    0.15,
    0.10,
    0.06,
    0.04,
    0.02,
    0.01,
    0.01,
    0.005,
    0.005,
]

# 3. Generación de líneas con margen aleatorio estricto entre 28% y 43%
for idx, pedido in enumerate(order_ids):
    num_articulos_distintos = np.random.choice(
        posibles_articulos, p=pesos_articulos_pedido
    )

    for _ in range(num_articulos_distintos):
        cat_elegida = np.random.choice(
            categorias_nombres, p=pesos_categorias
        )

        lista_art = catalogo[cat_elegida]
        articulo_tupla = lista_art[np.random.randint(0, len(lista_art))]

        nombre_articulo = articulo_tupla[0]
        p_min = articulo_tupla[1]
        p_max = articulo_tupla[2]

        # A. Precio de Venta Unitario dentro del rango
        precio_unitario = round(np.random.uniform(p_min, p_max), 2)

        # B. Margen objetivo en decimal (ej: 0.32 para 32%) entre 0.28 y 0.43
        margen_objetivo_decimal = np.random.uniform(0.28, 0.43)

        # C. Coste Unitario calculado matemáticamente
        coste_unitario = round(
            precio_unitario * (1 - margen_objetivo_decimal), 2
        )

        # Cantidad (de 1 a 5)
        cantidad = np.random.choice(
            [1, 2, 3, 4, 5], p=[0.65, 0.20, 0.10, 0.03, 0.02]
        )

        registros_finales.append(
            {
                "ID_Pedido": pedido,
                "ID_Cliente": clientes_base[idx],
                "Fecha": fechas_base[idx].date(),
                "Pais": paises_base[idx],
                "Segmento_Cliente": segmentos_base[idx],
                "Rango_Edad": edades_base[idx],
                "Genero": generos_base[idx],
                "Categoria": cat_elegida,
                "Articulo": nombre_articulo,
                "Cantidad": cantidad,
                "Precio_Unitario_EUR": precio_unitario,
                "Coste_Unitario_EUR": coste_unitario,
            }
        )

# Crear DataFrame
df = pd.DataFrame(registros_finales)

# 4. Cálculos financieros aplicados de forma vectorial impecable
df["Precio_Venta_Total_EUR"] = round(
    df["Precio_Unitario_EUR"] * df["Cantidad"], 2
)
df["Coste_Total_EUR"] = round(df["Coste_Unitario_EUR"] * df["Cantidad"], 2)

df["Margen_Unitario_EUR"] = round(
    df["Precio_Unitario_EUR"] - df["Coste_Unitario_EUR"], 2
)
df["Margen_Total_EUR"] = round(
    df["Precio_Venta_Total_EUR"] - df["Coste_Total_EUR"], 2
)

# Margen en formato decimal (dividido entre 100, ej: 0,35) listo para Power Query
df["Margen_Porcentaje"] = round(
    df["Margen_Total_EUR"] / df["Precio_Venta_Total_EUR"], 4
)

# Métricas de Carrito y Artículos por Pedido
df["Carrito_Medio_Pedido_EUR"] = (
    df.groupby("ID_Pedido")["Precio_Venta_Total_EUR"]
    .transform("sum")
    .round(2)
)
df["Total_Unidades_Pedido"] = (
    df.groupby("ID_Pedido")["Cantidad"].transform("sum").astype(int)
)

# 5. CONVERSIÓN DE DECIMALES A COMA (Formato Europeo para Power Query / Excel con comas)
columnas_decimales = [
    "Precio_Unitario_EUR",
    "Coste_Unitario_EUR",
    "Precio_Venta_Total_EUR",
    "Coste_Total_EUR",
    "Margen_Unitario_EUR",
    "Margen_Total_EUR",
    "Margen_Porcentaje",
    "Carrito_Medio_Pedido_EUR",
]

for col in columnas_decimales:
    # Formateamos con punto para conservar decimales y luego pasamos a coma europea
    if col == "Margen_Porcentaje":
        df[col] = df[col].apply(lambda x: f"{x:.4f}".replace(".", ","))
    else:
        df[col] = df[col].apply(lambda x: f"{x:.2f}".replace(".", ","))

# 6. Guardar en el CSV definitivo
os.makedirs("data", exist_ok=True)
nombre_archivo = "data/master_ecommerce_v3.csv"
df.to_csv(nombre_archivo, index=False, encoding="utf-8-sig")

print(
    f"¡Éxito! Archivo generado como '{nombre_archivo}'. Clientes recurrentes y porcentajes en formato decimal con comas listos para Power Query."
)
