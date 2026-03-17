from clases.herencia2.circulo import Circulo
from clases.herencia2.rectangulo import Rectangulo
from clases.herencia2.triangulo import Triangulo

def main():
    #def __init__(self,matricula,modelo,potenciaCV,numeroLicencia)
    circulo = Circulo("círculo", 5)
    print()
    print("*************")
    print("*************")
    print(circulo)
    circulo.dibujarCirculo()
    circulo.establecerColorCirculo()
    circulo.obtenerColorCirculo()
    #crear objeto de la clase
    
    rectangulo = Rectangulo("rectángulo", 10, 2)
    print()
    print("*************")
    print("*************")
    print(rectangulo)
    rectangulo.dibujarRectangulo()
    rectangulo.establecerColorRectangulo()
    rectangulo.obtenerColorRectangulo()
    
    triangulo = Triangulo("triángulo", [2,3], [5,6])
    print()
    print("*************")
    print("*************")
    print(triangulo)
    triangulo.dibujarTriangulo()
    triangulo.establecerColorTriangulo()
    triangulo.obtenerColorTriangulo()
if __name__=="__main__":
    main()