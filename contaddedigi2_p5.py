contador3 = 'contador de digitos'
print("Contador de digitos en un numero")

#después se solicita al usuario que ingrese un numero

num = int(input("Número entero: "))

#calculamos la cantidad de digitos del numero ingresado

if num == 0:
    digitos = 1
else:
    digitos = 0
    if num < 0:
        num = abs(num)
    while num != 0:
        num //= 10
        digitos += 1
print("El número tiene", digitos, "dígitos")
