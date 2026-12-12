# Definición de la clase Mascota (Programación Orientada a Objetos)


class Mascota:
    """Representa una mascota con sus atributos y comportamientos básicos."""

    def __init__(self, nombre, especie, edad):
        # Inicialización de los atributos del objeto
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Imprime en pantalla los datos de la mascota."""
        print("--- Información de la Mascota ---")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")

    def hacer_sonido(self):
        """Muestra el sonido característico según la especie de la mascota."""
        especie_min = self.especie.lower()
        if especie_min == "perro":
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif especie_min == "gato":
            print(f"{self.nombre} dice: ¡Miau, miau!")
        else:
            print(f"{self.nombre} hace un sonido característico de {self.especie}.")
        print("---------------------------------\n")