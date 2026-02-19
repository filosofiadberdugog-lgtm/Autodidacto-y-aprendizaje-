Algoritmo Punto_4_COntador_de_Pares_Impares 
	Definir cantidad, parares, impares, numeros, conteo Como Entero 
	
	Escribir "Ingrese la cantidad de numeros" 
	leer cantidad 
	
	contador <- 1 
	pares<- 0 
	impares<- 0
	
	leer numero 
	Mientras  contador <= cantidad hacer 
		Escribir  "ingrese el numero", contador, ":" 
		
		si numeros mod 2=0 Entonces
			pares<- pares + 1
		SiNo
			impares <- impares + 1
		FinSi
		
		contador<- contador + 1 
	FinMientras
	Escribir  "resultados: " 
	Escribir  "total de numero pares: ", pares 
	Escribir  "total de numeros impares: ", impares 
	
FinAlgoritmo
