import sqlite3
from datetime import datetime, date


class CafeService:

    def conectar_db(self):
        return sqlite3.connect("minicafe.db")

    # ---------- paquetes ----------
    def obtener_paquetes(self):
        """
        Regresa una lista de tuplas (id_paquete, nombre).
        """
        with self.conectar_db() as db:
            cursor = db.cursor()
            cursor.execute("SELECT id_paquete, nombre FROM paquetes")
            return cursor.fetchall()

    def paquete_existe(self, id_paquete: int) -> bool:
        with self.conectar_db() as db:
            cursor = db.cursor()
            cursor.execute(
                "SELECT 1 FROM paquetes WHERE id_paquete = ?",
                (id_paquete,)
            )
            return cursor.fetchone() is not None

    # ---------- ventas ----------
    def registrar_venta(self, id_paquete: int):
        """
        Inserta una venta con la fecha/hora actual.
        """
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self.conectar_db() as db:
            cursor = db.cursor()
            cursor.execute(
                "INSERT INTO ventas (fecha, id_paquete) VALUES (?, ?)",
                (fecha, id_paquete),
            )

    # ---------- reporte diario ----------
    def obtener_reporte_diario(self, dia: date | None = None):
        """
        Regresa:
          - dia_str: 'YYYY-MM-DD'
          - ventas: lista de (nombre_paquete, fecha_venta)
          - total: suma de lo vendido ese día
        """
        if dia is None:
            dia = date.today()

        dia_str = dia.strftime("%Y-%m-%d")

        with self.conectar_db() as db:
            cursor = db.cursor()

            # Detalle: solo nombre y fecha
            cursor.execute(
                """
                SELECT p.nombre, v.fecha
                FROM ventas v
                JOIN paquetes p ON v.id_paquete = p.id_paquete
                WHERE substr(v.fecha, 1, 10) = ?
                ORDER BY v.fecha
                """,
                (dia_str,),
            )
            ventas = cursor.fetchall()

            # Total vendido: suma de precios de los paquetes
            cursor.execute(
                """
                SELECT COALESCE(SUM(p.precio), 0)
                FROM ventas v
                JOIN paquetes p ON v.id_paquete = p.id_paquete
                WHERE substr(v.fecha, 1, 10) = ?
                """,
                (dia_str,),
            )
            total = cursor.fetchone()[0] or 0.0

        return dia_str, ventas, total