def es_primo(n): 
    ""DEVUELVE True si n es primo"" # type: ignore 
    if n<2:
        return False
    if n==2: 
        return True  
    if n%2 == 0: 
        return False
    for i in range(3, int(n**0.5)+1,2): 
        if n% i ==0: 
            return False
    return True

limite = 100
primos_gemelos = [] 
for num in range(3, limite -1): 
    if es_primo(num) and es_primo(num+2): 
        primos_gemelos.append((num,num+2)) 
        
print(f"primos gemelos entre 1 y {limite}:") 
for p1, p2 in primos_gemelos: 
    print (f"({p1}, {p2})") 
print (f"\n total encontrado: {len(primos_gemelos)} pares")   
