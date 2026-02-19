Algoritmo PLC_De_Carga //en siguiente ejercicio es para simular un programa logico de control que evalua el peso que pasa por un puent
	Definir carga Como real //carga que debe soportar el puente 
	Definir Luz_verde, Luz_amarilla, luz_roja Como Logico //las luces indicaran la peligrosiad que debe marcar el programa en cuento pase una carga 
	
	
	Escribir "==programa de seguimiento de carga==" 
	
	Mientras (Verdadero) hacer  // mientas es una funcion que incurre en un buqule lo que yo ponga en el escribir, por lo que se repetira 
		Escribir "_"
		escribir "ingresar el valor de la carga (toneladas):" 
		leer carga 
		
		si (carga <= 10) Entonces
			Escribir "la carga se considera segura" 
		FinSi
		si (carga >= 11) y (carga <= 35) Entonces
			Escribir  "la carga se considera moderada" 
		FinSi
		si (carga >= 36)  Entonces
			Escribir  "la carga se considera extrema" 
		FinSi
		si (carga = 37) y (carga >= 45) Entonces
			escribir "la carga se considera peligrosa"
		FinSi
		si (carga>= 46) Entonces
			Escribir "se sugiera la suspension de la operacion" 
		FinSi
 	FinMientras
	
FinAlgoritmo
