# Peça um número e mostre a tabuada dele de 1 a 10, no formato 5 x 3 = 15
n = int(input('Digite um número: '))
for c in range(1,11):
    print(f'{n} x {c} = {n * c}')
