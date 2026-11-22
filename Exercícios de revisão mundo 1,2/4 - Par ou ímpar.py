# Peça um número inteiro e diga se ele é par ou ímpar (dica: operador %)
print('O número é ímpar ou par?')
n = int(input('Digite um número inteiro: '))
if n % 2 == 0:
    print(f'O número {n} é par')
else:
    print(f'O número {n} é ímpar')
