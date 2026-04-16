#Ejercicio 1
class Persona:
    def __init__(self, nom, ci, edad):
        self.nombre = nom
        self.carnet = ci
        self.edad = edad
    def mostrar(self):
        print("Datos Personales")
        print("Nombre:", self.nombre)
        print("CI:", self.carnet)
        print("Edad:", self.edad)

class Estudiante(Persona):
    def __init__(self, nom, ci, edad, mat, car):
        super().__init__(nom, ci, edad)
        self.matricula = mat
        self.carrera = car
    def mostrar(self):
        print("\n--- Estudiante ---")
        super().mostrar()
        print("Matricula:", self.matricula)
        print("Carrera:", self.carrera)

class Docente(Persona):
    def __init__(self, nom, ci, edad, antig, sueldo):
        super().__init__(nom, ci, edad)
        self.antiguedad = antig
        self.sueldo = sueldo
    def mostrar(self):
        print("\n--- Docente ---")
        super().mostrar()
        print("Años de servicio:", self.antiguedad)
        print("Salario:", self.sueldo)

def mismaCarrera(e1, e2):
    return e1.carrera == e2.carrera
est1 = Estudiante("Ana", 111, 20, 1001, "Sistemas")
est2 = Estudiante("Luis", 222, 25, 1002, "Sistemas")
doc = Docente("Carlos", 333, 25, 10, 5000)
est1.mostrar()
est2.mostrar()
doc.mostrar()
print("\n--- Comparacion de Edad ---")
misma = False
if est1.edad == doc.edad:
    misma = True
if est2.edad == doc.edad:
    misma = True
if misma:
    print("Existe coincidencia de edad con el docente")
else:
    print("No hay coincidencias de edad")
print("\n--- Comparacion de Carrera ---")

if mismaCarrera(est1, est2):
    print("Ambos estudiantes son de la misma carrera")
else:
    print("Son de carreras diferentes")


























    
