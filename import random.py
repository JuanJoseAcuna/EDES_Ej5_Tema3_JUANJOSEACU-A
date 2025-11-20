import random
import statistics
while True:
    try:
        n = int(input("introduce cuantos decimales quieres(minimo 1000): "))
        if n >= 1000:
            break
        else:
            print("mas de 1000")
    except ValueError:
        print("numero entero por favor")
numeros = [random.random() for _ in range(n)]
media = statistics.mean(numeros)
varianza = statistics.variance(numeros)
desviacion = statistics.stdev(numeros)
print(f"\nCantidad de números generados: {n}")
print(f"Media: {media}")
print(f"Varianza: {varianza}")
print(f"Desviación estándar: {desviacion}")
