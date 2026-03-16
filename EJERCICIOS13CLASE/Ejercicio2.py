import math

radios =[2, 5, 7.5, 10]

areaCircunferencia =[]
diametro =[]

for radio in radios:
    areaCircunferencia.append(math.pi * math.pow(radio,2))
    diametro.append(2* math.pi* radio)

print(areaCircunferencia)
print(diametro)
     
for posicion in range(len(radios)):
    areaCircunferencia.append(radios[posicion], areaCircunferencia[posicion], diametro[posicion])

print(areaCircunferencia)