from clases.herencia1.figura import Figura

class Circulo(Figura):
    def __init__(self, nombre, radio):
        super().__init__(nombre)
        self.radio = radio 

    def __str__(self):
        return super().__str__()+" "+str(self.radio)
    
    def dibujarCirculo(self):
        print("Dibujando círculo")
        
    def establecerColorCirculo(self):
        print("Estableciendo color del círculo")
        
    def obtenerColorCirculo(self):
        print("Obteniendo color del círculo")