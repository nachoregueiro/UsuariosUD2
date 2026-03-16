import random

numeros = list(range(1,51))
print(numeros)

carton = random.sample(numeros,10)

print(carton)

bola = random.choice(numeros)
print(bola)

if bola in carton:
    print("asd")