# OPERADORES LOGICOS

# AND (El operador AND devuelve True si ambos operandos son True, de lo contrario devuelve False.)

print("Ingrese dos numeros para comparar si ambos son mayores que 10")
n1 = int(input("Ingrese un numero: "))
n2 = int(input("Ingrese otro numero: "))
print("¿Ambos numeros son mayores que 10?", n1 > 10 and n2 > 10)

# OR (El operador OR devuelve True si al menos uno de los operandos es True, de lo contrario devuelve False.)

print("Ingrese dos numeros para comparar si al menos uno es mayor que 10")
n1 = int(input("Ingrese un numero: "))
n2 = int(input("Ingrese otro numero: "))
print("¿Al menos uno de los numeros es mayor que 10?", n1 > 10 or n2 > 10)

# NOT (El operador NOT invierte el valor de un operando. Si el operando es True, devuelve False, y viceversa.)

print("Ingrese un numero para comparar si es mayor que 10")
n1 = int(input("Ingrese un numero: "))
print("¿El numero es mayor que 10?", not n1 <= 10)

