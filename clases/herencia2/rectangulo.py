from clases.herencia1.figura import Figura

class Rectangulo(Figura):
    def __init__(self, nombre, base, altura):
        super().__init__(nombre)
        self.base = base
        self.altura = altura 

    def __str__(self):
        return super().__str__()+" "+str(self.base)+" "+str(self.altura)
    
    def dibujarRectangulo(self):
        print("Dibujando rectángulo")
        
    def establecerColorRectangulo(self):
        print("Estableciendo color del rectángulo")
        
    def obtenerColorRectangulo(self):
        print("Obteniendo color del rectángulo")