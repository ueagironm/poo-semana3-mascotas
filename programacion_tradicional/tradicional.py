# Programa 1: Gestión de mascotas usando Programación Tradicional
# Se utilizan únicamente variables y funciones (sin clases ni objetos).


def registrar_mascota():
    """Solicita por teclado los datos básicos de una mascota y los retorna."""
    print("=== Registro de Mascota (Programación Tradicional) ===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato): ")

    # Validación para asegurar que la edad sea un número entero no negativo
    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue
            break
        except ValueError:
            print("Por favor, ingrese un número entero válido para la edad.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra de forma organizada la información de la mascota."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} años")
    print("---------------------------------")


def main():
    """Función principal que coordina el registro y la visualización."""
    nombre, especie, edad = registrar_mascota()
    mostrar_mascota(nombre, especie, edad)


# Punto de entrada del programa tradicional
if __name__ == "__main__":
    main()