lista= [200, 3000, 1500, 6000, 8000, 12000]
reajuste5000= 0.10
reajuste10000= 0.05
listareajustada= []
for preco in lista:
    if preco > 5000:
        precoreajustado= preco + (preco * reajuste5000)
        listareajustada.append(precoreajustado)
    elif preco <= 5000:
        precoreajustado= preco + (preco * reajuste10000)
        listareajustada.append(precoreajustado)
print(f'{listareajustada}')