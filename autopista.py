# Clase Vehiculo
class Vehiculo:
    def __init__(self, marca, modelo, velocidad_maxima):
        self.marca = marca
        self.modelo = modelo
        self.velocidad_maxima = velocidad_maxima
        self.velocidad_actual = 0

    def acelerar(self, incremento):
        self.velocidad_actual += incremento
        if self.velocidad_actual > self.velocidad_maxima:
            self.velocidad_actual = self.velocidad_maxima
        print(f"Velocidad actual: {self.velocidad_actual} km/h")

    def frenar(self, decremento):
        self.velocidad_actual -= decremento
        if self.velocidad_actual < 0:
            self.velocidad_actual = 0
        print(f"Velocidad actual: {self.velocidad_actual} km/h")

    def verificar_limite(self, limite):
        if self.velocidad_actual > limite:
            print(f"¡Atención! Superaste el límite de {limite} km/h con {self.velocidad_actual} km/h.")
        else:
            print(f"Velocidad dentro del límite ({limite} km/h). Actual: {self.velocidad_actual} km/h")


# Crear un vehículo de ejemplo
mi_auto = Vehiculo("Toyota", "Corolla", 180)

# Menú interactivo
while True:
    print(f"\nVehículo: {mi_auto.marca} {mi_auto.modelo} | Velocidad máxima: {mi_auto.velocidad_maxima} km/h | Velocidad actual: {mi_auto.velocidad_actual} km/h")
    print("Opciones:")
    print("1. Acelerar")
    print("2. Frenar")
    print("3. Verificar límite de velocidad")
    print("4. Salir")

    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        incremento = int(input("Ingresa la velocidad a aumentar (km/h): "))
        mi_auto.acelerar(incremento)
    elif opcion == "2":
        decremento = int(input("Ingresa la velocidad a reducir (km/h): "))
        mi_auto.frenar(decremento)
    elif opcion == "3":
        limite = int(input("Ingresa el límite de velocidad a verificar (km/h): "))
        mi_auto.verificar_limite(limite)
    elif opcion == "4":
        print("Saliendo del simulador de vehículo...")
        break
    else:
        print("Opción no válida. Intenta de nuevo.")