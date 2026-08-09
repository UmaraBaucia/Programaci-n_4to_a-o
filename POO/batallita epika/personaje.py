class Personaje:
    def __init__(self, nombre, vida, resistencia, poder_ataque):
        if vida + resistencia + poder_ataque != 100:
            raise ValueError("Los puntos deben sumar 100")

        self.nombre = nombre
        self.vida = vida
        self.resistencia = resistencia
        self.poder_ataque = poder_ataque

    def mostrar_estado(self):
        print(f"{self.nombre} -> Vida: {self.vida}, Resistencia: {self.resistencia}, Ataque: {self.poder_ataque}")

    def recibir_daño(self, daño):
        self.vida -= daño
        if self.vida < 0:
            self.vida = 0

    def atacar(self, enemigo):
        daño = self.poder_ataque - enemigo.resistencia
        if daño < 1:
            daño = 1

        enemigo.recibir_daño(daño)
        print(f"\n{self.nombre} ataca a {enemigo.nombre} y le causa {daño} de daño.")
        enemigo.mostrar_estado()

    def esta_vivo(self):
        return self.vida

