contador2 = 'contador de letras'

print("Contador de letras")

#primero se solicita al usuario que ingrese un texto


palabra = input("Ingrese una palabra: ").lower()

#calculamos la cantidad de veces que aparece la letra 'a' en la palabra ingresada

contador = 0
for letra in palabra:
    if letra == 'a':
        contador = contador + 1
print("La letra 'a' aparece", contador, "veces")
