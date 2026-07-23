numerosp = 'media de numeros positivos'
print("Calculo de la media de numeros positivos")

#solicitamos al usuario que ingrese la cantidad de numeros a ingresar

N = int(input("Número positivo: "))

#calculamos la media de los numeros positivos ingresados

i = 1
while True:
    print(i ** 2)
    i += 1
    if i > N:
        break
print("Secuencia de cuadrados hasta", N)
