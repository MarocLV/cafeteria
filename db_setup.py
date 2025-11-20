import sqlite3


class DBSetup:

    def conectar_db(self):
        return sqlite3.connect("minicafe.db")
    

    def _tabla_vacia(self, nombre_tabla: str) -> bool:
        with self.conectar_db() as db:
            cursor = db.cursor()
            cursor.execute(f"SELECT COUNT(*) FROM {nombre_tabla}")
            total = cursor.fetchone()[0]
        return total == 0


    def crear_tablas(self):
        with self.conectar_db() as db:
            cursor = db.cursor()

            # Tabla de paquetes
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS paquetes(
                    id_paquete INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    desc TEXT,
                    precio REAL NOT NULL
                )
                """
            )

            # Tabla de ventas
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS ventas(
                    id_venta INTEGER PRIMARY KEY AUTOINCREMENT,
                    fecha TEXT NOT NULL,
                    id_paquete INTEGER NOT NULL,
                    FOREIGN KEY (id_paquete) REFERENCES paquetes(id_paquete)
                )
                """
            )

            


    def cargar_paquetes(self):
        if not self._tabla_vacia("paquetes"):
            return
        
        paquetes = [
            (
                'Desayunito',
                'Huevos, tostadas, café y jugo',
                50.00
            ),
            (
                'Almuercito',
                'Pollo a la plancha, arroz y bebida',
                80.00
            ),
            (
                'Ensaladita',
                'Ensalada de pollo, sopa y bebida',
                60.00
            ),
            (
                'Comidita',
                'Sándwich de pollo, papas fritas y bebida',
                70.00
            ),
            (
                'Postrecito',
                'Postre del día y malteada',
                80.00
            )
        ]

        with self.conectar_db() as db:
            cursor = db.cursor()
            cursor.executemany(
                "INSERT INTO paquetes(nombre, desc, precio) VALUES (?,?,?)",
                paquetes
            )


    def cargar_bitacora_ventas(self):
        if not self._tabla_vacia("ventas"):
            return
        
        ventas = [
            ('2020-01-15 13:00:00', 3),
            ('2020-01-15 14:00:00', 1),
            ('2020-01-15 15:00:00', 3),
            ('2020-01-15 16:00:00', 4),
            ('2020-01-15 18:00:00', 5),
        ]

        with self.conectar_db() as db:
            cursor = db.cursor()
            cursor.executemany(
                "INSERT INTO ventas(fecha, id_paquete) VALUES (?,?)",
                ventas
            )


