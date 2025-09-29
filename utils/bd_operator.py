import sqlite3

class BDOperator:
    def __init__(self):
        self.conn = sqlite3.connect("base_datos/analisis_comercial.db")
        self.cursor = self.conn.cursor()
        pass

    def create_default_tables(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS producto_mas_vendido_cantidad (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto TEXT NOT NULL,
            cantidad INTEGER,
            fec_carga INTEGER
        )           
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS producto_mayor_facturacion (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto TEXT NOT NULL,
            facturacion_total INTEGER,
            fec_carga INTEGER
        )                
        """)

        self.cursor.execute("""                      
        CREATE TABLE IF NOT EXISTS facturacion_total_mes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            periodo TEXT NOT NULL,
            facturacion_total INTEGER,
            fec_carga INTEGER
        )                 
        """)



        self.conn.commit()

    
    def insert_data(self, tbl, data):
        columnas = ", ".join(data.keys())
        placeholders = ", ".join(["?"] * len(data))
        valores = tuple(data.values())

        query = f"INSERT INTO {tbl} ({columnas}) VALUES ({placeholders})"
        self.cursor.execute(query, valores)
        self.conn.commit()
        
    def fetch_data(self, query):
        self.cursor.execute(query)
        return self.cursor.fetchall()