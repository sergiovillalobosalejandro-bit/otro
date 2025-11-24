from funciones import *

ARCH_INV = "inventario.csv"
ARCH_VEN = "ventas.csv"

inventario = cargar_inventario(ARCH_INV)
ventas = cargar_ventas(ARCH_VEN)


def menu():
    while True:
        print("""
========= TIENDA ELECTRÓNICA =========

1. Ver inventario
2. Registrar producto
3. Actualizar producto
4. Eliminar producto
5. Registrar venta
6. Ver historial de ventas
7. Generar reportes
8. Guardar y salir
""")

        opcion = input("Opción: ")

        match opcion:
            case "1":
                print("\n--- INVENTARIO ---")
                for p in inventario:
                    print(p)

            case "2":
                registrar_producto(inventario)

            case "3":
                actualizar_producto(inventario)

            case "4":
                eliminar_producto(inventario)

            case "5":
                registrar_venta(inventario, ventas)

            case "6":
                print("\n--- HISTORIAL DE VENTAS ---")
                for v in ventas:
                    print(v)

            case "7":
                generar_reportes(inventario, ventas)

            case "8":
                guardar_inventario(ARCH_INV, inventario)
                guardar_ventas(ARCH_VEN, ventas)
                print("Datos guardados. Saliendo...")
                break

            case _:
                print("Opción inválida.")


menu()
