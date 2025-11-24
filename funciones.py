import csv
from datetime import datetime

# ------------------------------------------------------------
# Este archivo contiene TODAS las funciones de la aplicación.
# Maneja inventario, ventas, reportes, validaciones y CSV.
# ------------------------------------------------------------


# ---------------------------- INVENTARIO ---------------------------- #

def cargar_inventario(archivo):
    """Carga el inventario desde CSV. Si no existe, crea 5 productos base."""
    inventario = []

    try:
        with open(archivo, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            inventario = list(reader)

        # Convertir valores numéricos
        for p in inventario:
            p["precio"] = float(p["precio"])
            p["stock"] = int(p["stock"])
            p["garantia"] = int(p["garantia"])

    except FileNotFoundError:
        inventario = [
            {"nombre": "Televisor 50\"", "marca": "Samsung", "categoria": "TV", "precio": 1500, "stock": 10, "garantia": 24},
            {"nombre": "Portátil Pro", "marca": "Lenovo", "categoria": "Computo", "precio": 2800, "stock": 8, "garantia": 12},
            {"nombre": "Auriculares X", "marca": "Sony", "categoria": "Audio", "precio": 300, "stock": 25, "garantia": 6},
            {"nombre": "Consola Z5", "marca": "Sony", "categoria": "Gaming", "precio": 2500, "stock": 5, "garantia": 12},
            {"nombre": "Monitor 27\"", "marca": "LG", "categoria": "Monitores", "precio": 900, "stock": 12, "garantia": 18}
        ]

    return inventario


def guardar_inventario(archivo, inventario):
    """Guarda el inventario actualizado en CSV."""
    with open(archivo, "w", newline="", encoding="utf-8") as f:
        columnas = ["nombre", "marca", "categoria", "precio", "stock", "garantia"]
        writer = csv.DictWriter(f, fieldnames=columnas)
        writer.writeheader()
        writer.writerows(inventario)


def registrar_producto(inventario):
    """Agrega un producto al inventario."""

    print("\n--- Registro de Producto ---")

    nombre = input("Nombre: ").strip()
    marca = input("Marca: ").strip()
    categoria = input("Categoría: ").strip()

    try:
        precio = float(input("Precio unitario: "))
        stock = int(input("Cantidad en stock: "))
        garantia = int(input("Garantía (meses): "))
    except ValueError:
        print("Valores numéricos inválidos.")
        return

    inventario.append({
        "nombre": nombre,
        "marca": marca,
        "categoria": categoria,
        "precio": precio,
        "stock": stock,
        "garantia": garantia
    })

    print("Producto agregado correctamente.")


def buscar_producto(inventario, nombre):
    """Busca un producto por nombre."""
    return next((p for p in inventario if p["nombre"].lower() == nombre.lower()), None)


def actualizar_producto(inventario):
    """Modifica los datos de un producto existente."""
    nombre = input("\nNombre del producto a modificar: ")
    producto = buscar_producto(inventario, nombre)

    if not producto:
        print("Producto no encontrado.")
        return

    print("Dejar en blanco para no modificar.\n")

    nuevo_precio = input("Nuevo precio: ")
    nuevo_stock = input("Nuevo stock: ")

    if nuevo_precio:
        producto["precio"] = float(nuevo_precio)

    if nuevo_stock:
        producto["stock"] = int(nuevo_stock)

    print("Producto actualizado.")


def eliminar_producto(inventario):
    """Elimina un producto del inventario."""
    nombre = input("Producto a eliminar: ")
    producto = buscar_producto(inventario, nombre)

    if not producto:
        print("No existe.")
        return

    inventario.remove(producto)
    print("Producto eliminado.")


# ---------------------------- VENTAS ---------------------------- #

def cargar_ventas(archivo):
    """Carga las ventas desde CSV."""
    ventas = []
    try:
        with open(archivo, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            ventas = list(reader)

            for v in ventas:
                v["cantidad"] = int(v["cantidad"])
                v["precio_final"] = float(v["precio_final"])
    except FileNotFoundError:
        pass

    return ventas


def guardar_ventas(archivo, ventas):
    """Guarda las ventas en CSV."""
    with open(archivo, "w", newline="", encoding="utf-8") as f:
        columnas = ["cliente", "tipo_cliente", "producto", "cantidad", "fecha", "descuento", "precio_final"]
        writer = csv.DictWriter(f, fieldnames=columnas)
        writer.writeheader()
        writer.writerows(ventas)


def aplicar_descuento(tipo_cliente, precio):
    """Devuelve el precio aplicando un descuento según tipo de cliente."""
    descuentos = {"regular": 0, "vip": 0.10, "empleado": 0.25}
    descuento = descuentos.get(tipo_cliente.lower(), 0)
    return precio - (precio * descuento), descuento


def registrar_venta(inventario, ventas):
    """Registra una venta y actualiza el inventario."""

    print("\n--- Registrar Venta ---")
    cliente = input("Cliente: ")
    tipo_cliente = input("Tipo de cliente (regular/vip/empleado): ")

    nombre_producto = input("Producto vendido: ")
    producto = buscar_producto(inventario, nombre_producto)

    if not producto:
        print("Producto inexistente.")
        return

    try:
        cantidad = int(input("Cantidad: "))
    except ValueError:
        print("Cantidad inválida.")
        return

    if cantidad > producto["stock"]:
        print("Stock insuficiente.")
        return

    producto["stock"] -= cantidad

    subtotal = producto["precio"] * cantidad
    precio_final, descuento = aplicar_descuento(tipo_cliente, subtotal)

    venta = {
        "cliente": cliente,
        "tipo_cliente": tipo_cliente,
        "producto": producto["nombre"],
        "cantidad": cantidad,
        "fecha": datetime.now().strftime("%Y-%m-%d"),
        "descuento": f"{descuento*100}%",
        "precio_final": precio_final
    }

    ventas.append(venta)
    print(f"Venta registrada. Total: ${precio_final}")


# ---------------------------- REPORTES ---------------------------- #

def generar_reportes(inventario, ventas):
    """Genera todos los reportes solicitados."""

    print("\n--- REPORTES ---")

    if not ventas:
        print("No hay ventas registradas.")
        return

    # Top 3 productos más vendidos
    conteo = {}
    for v in ventas:
        nombre = v["producto"]
        conteo[nombre] = conteo.get(nombre, 0) + v["cantidad"]

    top3 = sorted(conteo.items(), key=lambda x: x[1], reverse=True)[:3]
    print("\nTop 3 productos más vendidos:")
    for p, c in top3:
        print(f"• {p}: {c} unidades")

    # Ventas agrupadas por marca
    print("\nVentas por marca:")
    ventas_marca = {}
    for v in ventas:
        prod = buscar_producto(inventario, v["producto"])
        marca = prod["marca"]
        ventas_marca[marca] = ventas_marca.get(marca, 0) + v["cantidad"]

    for m, c in ventas_marca.items():
        print(f"• {m}: {c} ventas")

    # Ingreso bruto y neto (lambda)
    subtotal = lambda v: v["precio_final"]

    ingresos = sum(subtotal(v) for v in ventas)
    print(f"\nIngreso neto total: ${ingresos}")

    # Rendimiento del inventario
    print("\nRendimiento del inventario:")
    for prod in inventario:
        vendido = conteo.get(prod["nombre"], 0)
        print(f"{prod['nombre']} → vendido {vendido} / stock {prod['stock']}")
