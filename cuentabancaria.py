# Simulador de Cuenta Bancaria

# Funciones para las operaciones
def depositar(saldo):
    cantidad = float(input("Ingrese la cantidad a depositar: "))
    if cantidad > 0:
        saldo += cantidad
        print(f"Depósito exitoso. Nuevo saldo: ${saldo:.2f}")
    else:
        print("Cantidad no válida.")
    return saldo

def retirar(saldo):
    cantidad = float(input("Ingrese la cantidad a retirar: "))
    if cantidad <= 0:
        print("Cantidad no válida.")
    elif cantidad > saldo:
        print("Saldo insuficiente para realizar el retiro.")
    else:
        saldo -= cantidad
        print(f"Retiro exitoso. Nuevo saldo: ${saldo:.2f}")
    return saldo

def consultar_saldo(saldo):
    print(f"Saldo actual: ${saldo:.2f}")


# Programa principal
saldo = 0.0  # Saldo inicial

while True:
    print("\n--- Simulador de Cuenta Bancaria ---")
    print("1. Depositar dinero")
    print("2. Retirar dinero")
    print("3. Consultar saldo")
    print("4. Salir")

    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        saldo = depositar(saldo)
    elif opcion == "2":
        saldo = retirar(saldo)
    elif opcion == "3":
        consultar_saldo(saldo)
    elif opcion == "4":
        print("Saliendo del simulador. ¡Gracias!")
        break
    else:
        print("Opción no válida. Intente de nuevo.")