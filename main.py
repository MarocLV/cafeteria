import os

from db_setup import DBSetup
from cafe_service import CafeService


# ---------- utilidades de consola ----------

def limpiar_consola():
    os.system("cls" if os.name == "nt" else "clear")


# ---------- lógica de interacción (CLI) ----------

def mostrar_paquetes_cli(service: CafeService):
    paquetes = service.obtener_paquetes()

    print("PAQUETES DISPONIBLES")
    print("--------------------")
    for id_paquete, nombre in paquetes:
        print(f"ID: {id_paquete}  |  Nombre: {nombre}")
    print()


def sistema_ventas(service: CafeService):
    """
    Opción 1: sistema de ventas
    1. Limpiar consola.
    2. Mostrar paquetes (ID y nombre).
    3. Preguntar qué paquete se ha vendido.
    4. Registrar la venta y repetir.
    5. Si el usuario escribe 'cancelar', regresar al menú.
    """
    while True:
        limpiar_consola()
        mostrar_paquetes_cli(service)
        print("Escribe el ID del paquete vendido.")
        print("Escribe 'cancelar' para volver al menú inicial.")
        respuesta = input("¿Qué paquete se ha vendido? ").strip()

        if respuesta.lower() == "cancelar":
            limpiar_consola()
            break

        # Validar entero
        try:
            id_paquete = int(respuesta)
        except ValueError:
            print("\n⚠ Debes escribir un número de ID válido.")
            input("Presiona Enter para continuar...")
            continue

        # Validar que exista el paquete
        if not service.paquete_existe(id_paquete):
            print("\n⚠ No existe un paquete con ese ID.")
            input("Presiona Enter para continuar...")
            continue

        # Registrar venta
        service.registrar_venta(id_paquete)
        print("\n✅ Venta registrada correctamente.")
        input("Presiona Enter para registrar otra venta o escribir 'cancelar' en la siguiente pantalla...")


def reporte_diario_cli(service: CafeService):
    limpiar_consola()
    dia_str, ventas, total = service.obtener_reporte_diario()

    print("REPORTE DIARIO")
    print("--------------")
    print(f"Fecha: {dia_str}\n")

    if not ventas:
        print("No hay ventas registradas el día de hoy.")
    else:
        for nombre, fecha in ventas:
            print(f"Paquete: {nombre}  |  Fecha: {fecha}")

        print("\n----------------------------")
        print(f"TOTAL VENDIDO EN EL DÍA: ${total:.2f}")

    print()
    input("Presiona Enter para volver al menú inicial...")
    limpiar_consola()


# ---------- menú principal ----------

def menu_principal(service: CafeService):
    while True:
        print("=== MENÚ PRINCIPAL MINICAFE ===")
        print("1. Sistema de ventas")
        print("2. Reporte diario")
        print("3. Salir")
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            sistema_ventas(service)
        elif opcion == "2":
            reporte_diario_cli(service)
        elif opcion == "3":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida.")
            input("Presiona Enter para continuar...")
            limpiar_consola()

# ---------- punto de entrada ----------

def main():
    # Configurar DB y cargar datos iniciales
    db_setup = DBSetup()
    db_setup.crear_tablas()
    db_setup.cargar_paquetes()
    db_setup.cargar_bitacora_ventas()

    service = CafeService()

    limpiar_consola()
    menu_principal(service)


if __name__ == "__main__":
    main()
