import pandas as pd
from utils.bd_operator import BDOperator
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandasql as psql


def graficar(facturacion_mes,path_grafico ="./graficos/facturacion_mes.png"):
    plt.figure(figsize=(10,6))
    plt.bar(facturacion_mes["periodo"].astype(str), facturacion_mes["facturacion_total"])

    plt.title("Facturación por Mes")
    plt.xlabel("Periodo")
    plt.ylabel("Total facturado")
    plt.xticks(rotation=45) 
    plt.gca().yaxis.set_major_formatter(ticker.StrMethodFormatter('{x:,.0f}'))

    plt.tight_layout()
    plt.savefig(path_grafico, dpi=300)

    plt.show()
    plt.close()


def main(path_csv,bd):

    try:
        # 1. Carga y Limpieza de datos =========================================================================================================
        
        df=pd.read_csv(path_csv)
        cant_registros_inicial=len(df)

        #Eliminamos filas con datos faltantes en columnas críticas 
        df=df.dropna(subset=["fecha", "producto"])       # tambien se puede eliminar si faltan datos en cantidad o precio_unitario quitando el filtro de subset
        cant_registros_dropna=len(df)
        print(f"Registros eliminados por datos faltantes: {cant_registros_inicial-cant_registros_dropna}")

        # Limpiamos datos negativos en 'cantidad' y 'precio_unitario'
        df=df[(df["cantidad"]>0) & (df["precio_unitario"]>0)]
        cant_registros_inconsistentes=len(df)
        print(f"Registros eliminados por datos inconsistentes: {cant_registros_dropna-cant_registros_inconsistentes}")


        # Modificacion de columnas =========================================================================================================    
        # Convertimos la columna 'fecha' a tipo datetime y manejamos errores
        df['fecha']     =   pd.to_datetime(df['fecha'],errors="coerce")
        df["periodo"]   =   df['fecha'].dt.to_period('M').dt.to_timestamp()
        df["total"]     =   df["cantidad"]*df["precio_unitario"]


        # 2. Análisis inicial =========================================================================================================
        producto_top_cantidad=df.groupby("producto").agg({"cantidad":"sum"}).reset_index().sort_values(by="cantidad",ascending=False).head(1)
        print(producto_top_cantidad)
        print("Producto con mayor cantidad vendida:",producto_top_cantidad["producto"].values[0])


        producto_mayor_facturacion=df.groupby("producto").agg(facturacion_total=("total","sum")).reset_index().sort_values(by="facturacion_total",ascending=False).head(1)
        print(producto_mayor_facturacion)


        facturacion_mes=df.groupby("periodo").agg(facturacion_total=("total","sum")).reset_index().sort_values(by="periodo",ascending=False)
        print(facturacion_mes)

        # Analisis adicional =========================================================================================================
        cant_producto_mes=df.groupby(["periodo","producto"]).agg({"cantidad":"sum"}).reset_index().sort_values(by="periodo",ascending=False)
        print(cant_producto_mes)

        facturacion_producto_mes=df.groupby(["periodo","producto"]).agg({"total":"sum"}).reset_index().sort_values(by="periodo",ascending=False)
        print(facturacion_producto_mes)


        # 3. Persistencia de datos =========================================================================================================
        # Insertamos Datos en la BD de forma dinamica =================================================================================================
        dict_insert = producto_top_cantidad.iloc[0].to_dict()
        dict_insert["fec_carga"] = int(pd.Timestamp.now().timestamp())
        bd.insert_data("producto_mas_vendido_cantidad", dict_insert)
        
        dict_insert2 = producto_mayor_facturacion.iloc[0].to_dict()
        dict_insert2["fec_carga"] = int(pd.Timestamp.now().timestamp())
        bd.insert_data("producto_mayor_facturacion", dict_insert2)
        
        dict_insert3 = facturacion_mes.iloc[0].to_dict()
        dict_insert3["periodo"] = dict_insert3["periodo"].strftime("%Y-%m-%d")
        dict_insert3["fec_carga"] = int(pd.Timestamp.now().timestamp())
        bd.insert_data("facturacion_total_mes", dict_insert3)
        
        #consulta 3 productos mas vendidos
        with open("./querys/top_3_productos.sql", "r") as f:
            query = f.read()

        result = psql.sqldf(query, locals())
        print(result)


        # 4. Visualizacion =========================================================================================================
        graficar(facturacion_mes) # la funcion guarda la imagen en formato png

        #5. Calculo total =========================================================================================================
        facturacion_total=calculo_total(df)
        print("facturacion total:",facturacion_total)

    
    except Exception as e:
        #Se puede implementar un control de errores mas detallado
        print("Error:", e)

def calculo_total(df):
    facturacion_total=df["total"].sum()
    return facturacion_total


if __name__ == "__main__":
    bd=BDOperator()
    path_csv='./data/ventas.csv'

    bd.create_default_tables()
    main(path_csv,bd)
