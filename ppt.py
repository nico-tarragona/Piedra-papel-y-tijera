jugador1 = input("Hola jugador1, ¿que elegis? piedra, papel o tijera?: ")
jugador2 = input("Hola jugador2, ¿que elegis? piedra, papel o tijera?: ")              

if(jugador1 == jugador2):
    print("Empate!")
elif(jugador1 == "piedra" and jugador2 == "tijera"):
    print("¡Jugador 1 gana!")
elif(jugador1 == "papel" and jugador2 == "piedra"):
    print("¡Jugador 1 gana!")
elif(jugador1 == "tijera" and jugador2 == "papel"):
    print("¡Jugador 1 gana!")
else:
    print("¡Jugador 2 gana!")