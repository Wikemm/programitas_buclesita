contador_impar = 'contador de numeros impares'
print("Contador de números impares")

#solicitamos al usuario que ingrese un numero 

N = int(input("Número positivo: "))
i = 1
while True:
    if i % 2 != 0:
        print(i, end=" ")
    i += 1
    if i > N:
        break
print("\nFin. Se mostraron los impares hasta", N)
