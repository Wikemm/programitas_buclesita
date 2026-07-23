adivinar = 'adivinar el numero aleatorio entre 1 y 100'
print("Adivinar el numero aleatorio entre 1 y 100")

#generamos un numero aleatorio entre 1 y 100

import random

secreto = random.randint(1, 100)
while True:
    intento = int(input("Adivina (1-100): "))
    if intento < secreto:
        print("Demasiado bajo")
    elif intento > secreto:
        print("Demasiado alto")
    else:
        print("¡Correcto! Era", secreto)
        break
print("Juego terminado. El número era", secreto)
