def es_primo(n):
    # Devuelve True si n es primo
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


# --- Validación de entrada ---
while True:
    try:
        numero = int(input("Ingresa un número entre 2 y 501: "))
        if 2 <= numero <= 501:
            break
        print("ERROR: solo agregar enteros positivos.")
    except ValueError:
        print("ERROR: solo agregar enteros positivos.")


# --- Detección de primos gemelos ---
primos_gemelos = []
for num in range(2, numero - 1):
    if es_primo(num) and es_primo(num + 2):
        primos_gemelos.append((num, num + 2))


# --- Salida ---
print("Números primos gemelos encontrados:")
for p1, p2 in primos_gemelos:
    print(f"({p1}, {p2})")

print(f"\nCantidad de primos gemelos de 1 a {numero}: {len(primos_gemelos)}")
