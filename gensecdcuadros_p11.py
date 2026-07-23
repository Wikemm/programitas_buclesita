generadorsecuencialdecuadros = 'generador secuencial de cuadros'

print("Generador secuencial de cuadros")

#pedimos al usuario que ingrese la cantidad de cuadros a generar

N = int(input("Número positivo: "))
i = 1
while True:
    print(i ** 2)
    i += 1
    if i > N:
        break
print("Secuencia de cuadrados hasta", N)
