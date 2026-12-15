# Peça um número inicial e faça uma contagem regressiva até 
# 0 usando while. No final,
# mostre "Fim!".
from time import sleep
n = int(input('Digite um número: '))
c = n + 1
while c != 0:
    c = c - 1
    sleep(1)
    print(c)
sleep(1)
print('FIM')
