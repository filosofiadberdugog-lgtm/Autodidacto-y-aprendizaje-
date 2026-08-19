#operadores comparativos
print("Ingrese dos numeros para comparar si ambos son mayores de 10") 
n2 = int (input("ingrese un numero: ")) 
n1 = int (input("ingrese otro numero: ")) 
print("¿Ambos numerps son mayores que 10?", n1 > 10 and n2 >10) 

#el operador or devuelve True si al menos uno de los operadores es True, de lo contrario devuelve False. 
print("ingrese dos numeros para comprar si al menos uno es mayor que 10") 
n1 =int(input(input("ingre un numero: "))) 
n2 = int(input(input("ingre otro numero"))) 
print("¿Al menos uno de los numeros es mayor que 10?", n1 > 10 or n2>10) 

#NOT el operador NOT invierte el valor de un operador si el operador es Truem devuelve False y viceversa. 
print("ingrese un numero para comprar si es mayor que 10") 
n1 = int(input("ingrese un numero: ")) 
print("¿el numero es mayor que 10?", not n1<=10) 