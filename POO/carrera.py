from personaje import Personaje
personajes = []
menu = '''
1. Agregar participantes
2.Correr carrera
3. Salir
'''
while True:
    print(menu)
    opcion = int(input("Seleccioná una opción: "))
    if opcion == 1:
        nombre = input("Ingresá el nombre del personaje: ")
        altura = int(input("Ingresá la altura del personaje en cm: "))
        velocidad = float(input("Ingresá la velocidad del personaje: "))
        resistencia = int(input("Ingresá la resistencia del personaje: "))
        fuerza = int(input("Ingresá la fuerza del personaje: "))
        personaje = Personaje(nombre, altura, velocidad, resistencia, fuerza)
        print(f"Personaje {personaje.nombre} creado.")
    
    elif opcion == 2:
        tiempo = personaje.correr()
        print(f"El tiempo de  carrera de {personaje.nombre} es: {tiempo} segundos.")
    elif opcion == 3:
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida. Por favor, seleccione una opción del menú.")
