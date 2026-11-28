# Peça três números e mostre qual é o maior, usando if, elif e else
n1 = int(input('Digite um número: '))
n2 = int(input('Digite um número: '))
n3 = int(input('Digite um número: '))
if n1 >= n2 and n1 >= n3:
    print(f'{n1} é o maior entre os três números')
elif n2 >= n1 and n2 >= n3:
    print(f'{n2} é o maior entre os três números')
else:
    print(f'{n3} é o maior entre os três números')
