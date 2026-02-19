Algoritmo Punto_2_CIclo_Mientras 
	Definir contador, multiplos  Como Entero
	contador <- 1 //NUM sera nuestro contador para no sumistar dos variables como numero y conteo 
	multiplos <- 0 // los multiplos de 3 son iguales a 0 
	
	mientras contador <= 200 Hacer// esto es la frontera de los numeros que deben ser contenidos 
		si contador mod 3=0 Entonces // mod es la operacion matematica que se llevara a cabo para el conteo 
			Escribir "contador", contador; 
			multiplos <- multiplos+1 
			contador <- contador+4
		SiNo
			contador<- contador+1
		FinSi
		
	FinMientras
	
	Escribir "los valor encontrados multiplos de 3 son: ", multiplos 
	

	
FinAlgoritmo
