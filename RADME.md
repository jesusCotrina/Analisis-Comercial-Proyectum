# Proyecto: Análisis de Ventas

Este proyecto implementa un flujo de análisis de datos de ventas a partir de un archivo CSV.
Incluye limpieza, análisis, persistencia en base de datos, visualización y pruebas automatizadas.

---

## Estructura del proyecto

```
PROYECTUM PRUEBA TECNICA
│
├── base_datos/
│   └── analisis_comercial.db        # Base de datos SQLite generada automáticamente
│
├── data/
│   └── ventas.csv                   # Archivo de datos de entrada
│
├── graficos/
│   └── facturacion_mes.png          # Gráfico generado con matplotlib (facturación mensual)
│
├── querys/
│   └── top_3_productos.sql          # Consulta SQL de ejemplo: top 3 productos más vendidos
│
├── utils/
│   └── bd_operator.py               # Clase para manejar conexión e inserción en la BD
│
├── main.py                          # Script principal del análisis
├── test_calculo_total.py            # Test con pytest para validar cálculo de facturación total
├── requirements.txt                 # Librerías necesarias
└── README.md                        # Este archivo
```

## 1. Ejecución del proyecto

### 1. Instalar dependencias

Crea un entorno virtual (opcional) y ejecuta:

```bash
pip install -r requirements.txt
```

### 2. Ejecutar análisis

```bash
python main.py
```

Esto:

* Limpia y procesa los datos de `ventas.csv`.
* Imprime los análisis en consola.
* Inserta resultados en SQLite.
* Genera el gráfico en `graficos/facturacion_mes.png`.

### 3. Consultar BD

Puedes abrir la base de datos con `DB Browser for SQLite` y ejecutar la consulta:

```sql
SELECT * FROM producto_mas_vendido_cantidad;
```

O cargar el archivo `querys/top_3_productos.sql`.

### 4. Ejecutar pruebas

```bash
pytest -v
```

---

## 2. Visualización

Se genera un gráfico de barras con **matplotlib** mostrando la facturación total por mes.
El archivo se guarda en:

```
./graficos/facturacion_mes.png
```

---

## 3. Prueba automatizada

Con **pytest** se valida la función `calculo_total(df)` definida en `main.py`.

Ejemplo de ejecución:

```bash
pytest test_calculo_total.py
```
