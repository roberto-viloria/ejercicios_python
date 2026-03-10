# Clase Producto
class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def verificar_disponibilidad(self, cantidad):
        if cantidad <= self.stock:
            print(f"Hay suficiente stock de {self.nombre} ({self.stock} unidades disponibles).")
            return True
        else:
            print(f"No hay suficiente stock de {self.nombre} ({self.stock} unidades disponibles).")
            return False

    def vender(self, cantidad):
        if self.verificar_disponibilidad(cantidad):
            self.stock -= cantidad
            print(f"Se vendieron {cantidad} unidades de {self.nombre}. Stock restante: {self.stock}")
        else:
            print(f"No se pudo vender {cantidad} unidades de {self.nombre}.")

    def reabastecer(self, cantidad):
        self.stock += cantidad
        print(f"Se reabastecieron {cantidad} unidades de {self.nombre}. Stock actual: {self.stock}")


# Crear el producto Laptop
laptop = Producto("Laptop", 1200, 10)

# Programa interactivo solo con Laptop
while True:
    print(f"\nProducto: {laptop.nombre} (Stock: {laptop.stock}, Precio: {laptop.precio})")
    print("Opciones:")
    print("1. Verificar disponibilidad")
    print("2. Vender unidades")
    print("3. Reabastecer unidades")
    print("4. Salir")

    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        cantidad = int(input("¿Cuántas unidades quieres verificar? "))
        laptop.verificar_disponibilidad(cantidad)
    elif opcion == "2":
        cantidad = int(input("¿Cuántas unidades quieres vender? "))
        laptop.vender(cantidad)
    elif opcion == "3":
        cantidad = int(input("¿Cuántas unidades quieres reabastecer? "))
        laptop.reabastecer(cantidad)
    elif opcion == "4":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción no válida. Intenta de nuevo.")