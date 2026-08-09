from personaje import Personaje

menu = """

1. Agregar participantes
2. Iniciar batalla
3. Salir
   """

personaje1 = None
personaje2 = None

while True:

    print(menu)
    opcion = input("Elegí una opción: ")

    if opcion == "1":

        nombre = input("Nombre: ")
        vida = int(input("Vida: "))
        resistencia = int(input("Resistencia: "))
        poder_ataque = int(input("Poder de ataque: "))

        nuevop = Personaje(nombre, vida, resistencia, poder_ataque)

        if personaje1 is None:
            personaje1 = nuevop
            print("Personaje agregado.")

        elif personaje2 is None:
            personaje2 = nuevop
            print("Personaje agregado.")

        else:
            print("Ya hay dos personajes.")

    elif opcion == "2":

        if personaje1 is None or personaje2 is None:
            print("Primero tenés que crear dos personajes.")

        else:
            print("\n¡COMIENZA LA BATALLA!\n")

            while personaje1.esta_vivo() and personaje2.esta_vivo():
                personaje1.atacar(personaje2)
                personaje1.mostrar_estado()
                personaje2.mostrar_estado()

                if personaje2.esta_vivo():
                    personaje2.atacar(personaje1)
                    personaje1.mostrar_estado()
                    personaje2.mostrar_estado()

            if personaje1.esta_vivo():
                print(personaje1.nombre, "¡GANÓ LA BATALLA!")
            else:
                print(personaje2.nombre, "¡GANÓ LA BATALLA!")

    elif opcion == "3":
        print("Saliendo...")
        break

    else:
        print("Opción incorrecta.")

