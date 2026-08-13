# 📊 Dashboard de Ventas en E-commerce (Europa) (Generado con IA y Python)

## 📖 Descripción del Proyecto
Este proyecto simula y analiza el rendimiento de ventas de un e-commerce en el mercado europeo (Alemania, Francia, España, Italia, Reino Unido y Países Bajos). 

El objetivo principal es transformar datos brutos en un **Dashboard Ejecutivo en Excel** utilizando **Power Query** para la limpieza y transformación de los datos, permitiendo monitorizar ingresos, costes en Euros (€), márgenes de beneficio y comportamiento de clientes por países y categorías, rangos de edad y sexo.

---

## 🗂 Estructura del Proyecto
- `data/`: Contiene el dataset maestro (`master_ecommerce_v3.csv`).
- `src/`: Contiene el código de Python utilizado para generar y estructurar los datos iniciales.
- `dashboard/`: Archivo de Excel con el modelo de datos, conexiones de Power Query y el cuadro de mando final.
- `README.md`: Documentación del proyecto.

---

## 🛠 Herramientas y Requisitos
Para replicar este proyecto se han utilizado las siguientes herramientas:
- **Python (Opcional si se quieren re-generar los datos):** Se necesitaran las bibliotecas `pandas` y `numpy`.
- **Microsoft Excel:** Con la herramienta **Power Query** integrada para la importación y transformación de datos.

---

## 🔄 Flujo de Trabajo (Paso a Paso)
1. **Generación de Datos:** Se ejecuta el script de Python (`src/generar_datos.py`) para obtener el dataset maestro con transacciones en Euros.
2. **Transformación con Power Query:** Se importa el archivo `master_ecommerce_esp.csv` a Excel mediante Power Query para limpiar tipos de datos, cambiar tipos, verificar nulos y preparar las tablas.
2.1 **Se inserta columna calculada para detectar pedidos únicos.
3. **Modelado y Dashboard:** Se construye el cuadro de mando interactivo en Excel utilizando tablas y gráficos dinámicos, segmentaciones y KPIs clave de negocio.

---

## 📊 Resultados y Conclusiones del Dashboard
- **Mercados Clave:** Alemania y Francia concentran la mayor parte de la facturación en Europa.
- **Rentabilidad:** La categoría de *Electrónica* aporta mayor volumen de ingresos, mientras que *Oficina en casa* ofrece márgenes estables enfocados al sector B2B.
- **Impacto de Power Query:** Permite automatizar la actualización del dashboard con solo reemplazar el archivo CSV de datos cuando sea necesario.

---

## 🔄 Próximos pasos (Roadmap)
Para llevar este proyecto al siguiente nivel de madurez analítica, se contemplan las siguientes líneas de trabajo futuras:

- **Despliegue del Dashboard: Conectar el dataset maestro a un entorno de Power BI Service o Tableau Public para la automatización de la actualización de datos.
- **Modelado Predictivo: Integrar un modelo de Machine Learning (ej. Random Forest o XGBoost) para la predicción de la demanda estacional por país.
- **Análisis de Cesta de Compra (Market Basket Analysis): Aplicar reglas de asociación (Algoritmo Apriori) para identificar patrones de venta cruzada (cross-selling).
- **Integración Logística: Incorporar variables de costes de envío y tiempos de entrega estimados por región europea.

---


## ✒ Autor
David Antonio Jimenez del Pino


