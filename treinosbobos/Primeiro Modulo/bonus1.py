meta = 1000
vendas = 1200
vendasempresa = 90000000
metaempresa = 10000
if vendas >= meta and vendasempresa >= metaempresa:
    bonus = 500
    print(f'Parabens, seu bonus este mes eh de R$ {bonus}')
else:
    bonus = 0
    print('Voce nao bateu a meta esse mes, tente novamente no proximo mes')
if vendasempresa <= metaempresa:
    bonus = 0
    print('A empresa nao bateu a meta esse mes, tente novamente no proximo mes')