# contar la cantidad de vocales y consonantes
print("Contador de vocales y consonantes en una palabra")
 
#después se solicita al usuario que ingrese un texto

while True:
    letra = input("Ingrese letra (espacio termina): ")
    if letra == " ":
        break
    letra = letra.lower()
    if letra in "aeiou":
        print("Vocal")
    else:
        print("Consonante")
print("Programa finalizado")

