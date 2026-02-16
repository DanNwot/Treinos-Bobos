listaprecos = [100, 200, 300, 400, 500]
reajuste = 0.05
listanova = []
for preco in listaprecos:
    precoreajustado = preco + (preco * reajuste)
    listanova.append(precoreajustado)
print(f'{listanova}')