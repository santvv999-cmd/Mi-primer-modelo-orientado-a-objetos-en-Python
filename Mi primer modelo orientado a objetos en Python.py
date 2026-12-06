# Programa: Registro de mascotas
# Asignatura: Programación Orientada a Objetos
# Semana 2: Técnicas de programación

# Definición de la clase
class Mascota:

    # Constructor
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar información
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Método para emitir un sonido
    def emitir_sonido(self):
        if self.especie.lower() == "perro":
            print(self.nombre, "dice: ¡Guau guau!")
        elif self.especie.lower() == "gato":
            print(self.nombre, "dice: ¡Miau miau!")
        elif self.especie.lower() == "ave":
            print(self.nombre, "dice: ¡Pio pio!")
        else:
            print(self.nombre, "emite un sonido")


# Creación de objetos
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Michi", "Gato", 2)
mascota3 = Mascota("Luna", "Ave", 1)


# Utilización de los objetos
print("===== REGISTRO DE MASCOTAS =====")

print("\n--- Mascota 1 ---")
mascota1.mostrar_informacion()
mascota1.emitir_sonido()

print("\n--- Mascota 2 ---")
mascota2.mostrar_informacion()
mascota2.emitir_sonido()

print("\n--- Mascota 3 ---")
mascota3.mostrar_informacion()
mascota3.emitir_sonido()
