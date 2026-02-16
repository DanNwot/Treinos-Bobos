salariosfunc = [1000, 2000, 3000, 4000, 5000]
reajuste = 0.10
listanova = []
def somasalarios(salarios):
    total = 0
    for salario in salarios:
        total += salario
    print(f'Total de salarios: R$ {total:.2f}')
def reajustesalarios(salarios, reajuste):
    for salario in salarios:
        salarioreajustado = salario + (salario * reajuste)
        listanova.append(salarioreajustado)
    print(f'{listanova}')
def comparacaosalarios(salariosfunc, listanova):
    diferenca = listanova - salariosfunc
    print(f'A diferenca total de salarios eh de R$ {diferenca:.2f}')