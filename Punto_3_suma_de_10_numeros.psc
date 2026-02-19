Algoritmo Punto_3_suma_de_10_numeros 
	Definir acomulador, conteo, numero Como Entero //la variable numero termina siendo una variable (vacia) o es una funcion ya dada? 
	acomulador<- 0 //Guarda la operacion de los numero, osea es por el cuan comenzaran las sumas 
	conteo<- 1 // contara los numeros que le fijemos en este caso 10 numeros 
	
	mientras conteo <=10 Hacer
		Escribir "ingrese un numero para el acomulador", conteo, ":" 
		leer numero
		acomulador<- acomulador + numero 
		conteo<- conteo+1 
		
	FinMientras
	Escribir "la suma total es: ", acomulador;   
	
FinAlgoritmo
