# mascota.py
# Definición de la clase Mascota

class Mascota:
    def __init__(self, nombre, especie, edad):
        """
        Método constructor (__init__). Se ejecuta al crear un objeto.
        Define los atributos de la mascota.
        """
        self.nombre = nombre       # Atributo: Nombre de la mascota
        self.especie = especie     # Atributo: Especie (Perro, Gato, etc.)
        self.edad = edad           # Atributo: Edad en años

    def mostrar_informacion(self):
        """
        Método para imprimir los atributos del objeto de manera organizada.
        """
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    def hacer_sonido(self):
        """
        Método que simula el sonido de la mascota dependiendo de su especie.
        """
        # Convertimos a minúsculas para evitar problemas con mayúsculas/minúsculas
        esp = self.especie.lower()
        if "perro" in esp:
            print(f"{self.nombre} dice: ¡Guau! ¡Guau!")
        elif "gato" in esp:
            print(f"{self.nombre} dice: ¡Miau! ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido característico de su especie.")# mascota.py
# Definición de la clase Mascota

class Mascota:
    def __init__(self, nombre, especie, edad):
        """
        Método constructor (__init__). Se ejecuta al crear un objeto.
        Define los atributos de la mascota.
        """
        self.nombre = nombre       # Atributo: Nombre de la mascota
        self.especie = especie     # Atributo: Especie (Perro, Gato, etc.)
        self.edad = edad           # Atributo: Edad en años

    def mostrar_informacion(self):
        """
        Método para imprimir los atributos del objeto de manera organizada.
        """
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    def hacer_sonido(self):
        """
        Método que simula el sonido de la mascota dependiendo de su especie.
        """
        # Convertimos a minúsculas para evitar problemas con mayúsculas/minúsculas
        esp = self.especie.lower()
        if "perro" in esp:
            print(f"{self.nombre} dice: ¡Guau! ¡Guau!")
        elif "gato" in esp:
            print(f"{self.nombre} dice: ¡Miau! ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido característico de su especie.")