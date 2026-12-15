# Peça um número N e use um laço (for ou while) para calcular a soma de todos os números
# de 1 até N
n = int(input('Digite um número: '))
co = 0
for c in range(1, n + 1):
    co = co + c
    print(f'{c}')
print(f'A soma dos números é :{co}')
