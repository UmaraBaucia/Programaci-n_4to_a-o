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
    pass