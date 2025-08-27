nombre1 = input("Nombre del jugador1: ")
nombre2 = input("Nombre del jugador2: ")

jugador1 = nombre1
jugador2 = nombre2

puntos_jugador1 = 0
puntos_jugador2 = 0
puntos_max = 3




while puntos_jugador1 < puntos_max and puntos_jugador2 < puntos_max:

    jugador1 = input("Hola juador1! ¿Que eliges? ¿Piedra, papel o tijera?: ").lower()
    jugador2 = input("Hola juador2! ¿Que eliges? ¿Piedra, papel o tijera?: ").lower()

    if jugador1 == jugador2:
        print("Ha sido un empate, continue jugando")

    elif (jugador1 == "piedra" and jugador2 == "tijera") or (jugador1 =="tijera" and jugador2 == "papel") or (jugador1 == "papel" and jugador2 == "piedra"):
        print ('Ha ganado:', nombre1)
        puntos_jugador1 += 1
    else:
        print ('Ha ganado:', nombre2)
        puntos_jugador2 += 1


if (puntos_jugador1 == puntos_max):
    print('Felicidades, has ganado el juego ', nombre1)

else:
    print(f"Felicidades {nombre2}, has ganado el juego",)





