#desarrollar la clase Personaje  con #atributo de clase "estado = True" #vivo.
#  Y el constructor y los atributos (nombre, altura, velocidad, resistencia, fuerza) 
#   dos metodos, correr y recuperarse
class Personaje:
    estado = True

    def __init__(self, nombre, altura, velocidad, resistencia, fuerza):
        self.nombre = nombre
        self.altura = altura
        self.velocidad = velocidad
        self.resistencia = resistencia
        self.fuerza = fuerza

    def correr(self):        
        if self.estado==True:
            distancia = 1000
            tiempo = distancia / self.velocidad
            return tiempo
        else :
            print("El personaje no puede correr porque esta muerto")

    def recuperarse(self):
        self.resistencia += 10
        print(f"{self.nombre} se recuperó. Resistencia actual: {self.resistencia}")

    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Altura: {self.altura} cm")
        print(f"Velocidad: {self.velocidad} m/s")
        print(f"Resistencia: {self.resistencia}")
        print(f"Fuerza: {self.fuerza}") 