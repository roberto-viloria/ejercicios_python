class Libro:

    def __init__(self):
        # Nombre y autor ya definidos
        self.titulo = "Cien años de soledad"
        self.autor = "Gabriel García Márquez"
        self.numero_paginas = 0

    def pedir_paginas(self):
        while True:
            try:
                paginas = int(input(f"Ingrese el número de páginas para '{self.titulo}': "))
                if paginas > 0:
                    self.numero_paginas = paginas
                    break
                else:
                    print("El número de páginas debe ser mayor que 0. Intente de nuevo.")
            except ValueError:
                print("Por favor, ingrese un número válido.")

    def mostrar_informacion(self):
        print("\nInformación del libro:")
        print(f"Nombre: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Número de páginas: {self.numero_paginas}")

    def actualizar_paginas(self):
        while True:
            try:
                nuevas_paginas = int(input("Ingrese el nuevo número de páginas: "))
                if nuevas_paginas > 0:
                    self.numero_paginas = nuevas_paginas
                    print(f"¡Listo! Ahora '{self.titulo}' tiene {self.numero_paginas} páginas.")
                    break
                else:
                    print("El número debe ser mayor que 0. Intente de nuevo.")
            except ValueError:
                print("Por favor, ingrese un número válido.")


def menu():
    libro = Libro()
    libro.pedir_paginas()

    while True:
        libro.mostrar_informacion()
        print("\nOpciones:")
        print("1. Actualizar número de páginas")
        print("2. Salir")

        opcion = input("Seleccione una opción (1 o 2): ")
        if opcion == "1":
            libro.actualizar_paginas()
        elif opcion == "2":
            print("Programa finalizado. ¡Gracias!")
            break
        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    menu()