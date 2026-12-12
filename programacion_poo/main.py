# Programa principal que crea y utiliza objetos de la clase Mascota

from mascota import Mascota


def main():
    """Crea al menos dos objetos Mascota y ejecuta sus métodos."""
    print("=== Gestión de Mascotas (Programación Orientada a Objetos) ===\n")

    # Creación de dos objetos diferentes a partir de la clase Mascota
    mascota1 = Mascota("Cuál", "Perro", 16)
    mascota2 = Mascota("Flufi", "Gato", 3)

    # Ejecución de métodos para el primer objeto
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    # Ejecución de métodos para el segundo objeto
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


# Punto de entrada del programa orientado a objetos
if __name__ == "__main__":
    main()