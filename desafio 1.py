porcao = float(input('Quantas porções você tem? '))
consumo =  float(input('Quantas porções diárias usará? '))
durabilidade = porcao // consumo #poderia por int() aqui também

print(f'\n Você tem {durabilidade:.0f} dias de porção')
print(f'\n Você tem {int(durabilidade)} dias de porção')