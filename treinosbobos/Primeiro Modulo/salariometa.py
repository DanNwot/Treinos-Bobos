salariofunc= 2000
aumentoano= 0.10
tempo = 0
while salariofunc <= 10000:
    salariofunc = salariofunc + (salariofunc * aumentoano)
    tempo = tempo + 1
print(f'{tempo}')