factorial = 'calcular factorial de un numero'

print("Calculo de la factorial de un numero")

#orimero se solicita al usuario que ingrese un numero

num = int(input("Número para factorial: "))
factorial = 1
if num < 0:
    print("Factorial no definido para negativos")
else:
    for i in range(1, num + 1):
    #calculamos el factorial multiplicando los numeros desde 1 hasta el numero ingresado
        factorial *= i
    print("El factorial de", num, "es:", factorial)
