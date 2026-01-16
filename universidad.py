# -------- CLASE BASE --------
class Persona:
    def __init__(self, nombre, edad):
        # Atributos de la persona
        self.nombre = nombre
        self.__edad = edad   # Atributo privado (encapsulación)

    # Método para mostrar información
    def presentarse(self):
        print("Hola, soy", self.nombre, "y tengo", self.__edad, "años.")

    # Método para obtener la edad
    def get_edad(self):
        return self.__edad


# -------- CLASE DERIVADA --------
class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        # Llamamos al constructor de la clase Persona
        super().__init__(nombre, edad)
        self.carrera = carrera

    # Polimorfismo: este método es diferente al de Persona
    def presentarse(self):
        print("Hola, soy", self.nombre,
              "estudio", self.carrera,
              "y tengo", self.get_edad(), "años.")


# -------- PROGRAMA PRINCIPAL --------

# Crear un objeto de la clase Persona
persona1 = Persona("Carlos", 45)

# Crear un objeto de la clase Estudiante
estudiante1 = Estudiante("Daniel", 19, "Ingeniería en Sistemas")

# Llamar a los métodos
persona1.presentarse()
estudiante1.presentarse()
