salariofunc = 2000
aumentoano = 0.10
tempo = 10
for ano in range(tempo):
    salariofunc = salariofunc + (salariofunc * aumentoano)
    print(f'Seu salario no ano {ano} sera de R$ {salariofunc:.2f}')
print(f'{salariofunc:.2f}')