#Ejercicio 2
import math
from abc import ABC, abstractmethod
class Figura(ABC):
    def __init__(self, c):
        self.color = c
    @abstractmethod
    def obtenerArea(self):
        pass
class Cuadrado(Figura):
    def __init__(self, l, c):
        super().__init__(c)
        self.lado = l
    def obtenerArea(self):
        area = self.lado * self.lado
        return area
    def mostrar(self):
        print("Figura: Cuadrado")
        print("Lado:", self.lado, "| Color:", self.color)

class Triangulo(Figura):
    def __init__(self, a, b, c, col):
        super().__init__(col)
        self.l1 = a
        self.l2 = b
        self.l3 = c
    def obtenerArea(self):
        p = (self.l1 + self.l2 + self.l3) / 2
        area = math.sqrt(p * (p - self.l1) * (p - self.l2) * (p - self.l3))
        return area
    def mostrar(self):
        print("Figura: Triangulo")
        print("Lados:", self.l1, self.l2, self.l3, "| Color:", self.color)

class Redondo(Figura):
    def __init__(self, r, col):
        super().__init__(col)
        self.radio = r
    def obtenerArea(self):
        return math.pi * self.radio * self.radio
    def mostrar(self):
        print("Figura: Redondo")
        print("Radio:", self.radio, "| Color:", self.color)

cuad1 = Cuadrado(4, "Rojo")
cuad2 = Cuadrado(6, "Azul")
tri1 = Triangulo(3, 4, 5, "Verde")
tri2 = Triangulo(5, 5, 6, "Amarillo")
cir1 = Redondo(2, "Negro")
cir2 = Redondo(4, "Blanco")
print("\n=== CUADRADOS ===")
cuad1.mostrar()
cuad2.mostrar()
print("\n=== TRIANGULOS ===")
tri1.mostrar()
tri2.mostrar()
print("\n=== REDONDOS ===")
cir1.mostrar()
cir2.mostrar()
print("\n=== COMPARACION ===")
areaCuad = cuad1.obtenerArea()
areaTri = tri1.obtenerArea()
if areaCuad >= areaTri:
    print("Mayor area: Cuadrado color", cuad1.color)
else:
    print("Mayor area: Triangulo color", tri1.color)
































    
