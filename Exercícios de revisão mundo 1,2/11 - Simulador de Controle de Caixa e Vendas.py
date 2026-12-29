# Simulador de Controle de Caixa e Vendas.
# Você foi contratado para criar um sistema simples de caixa
# para uma pequena loja. O programa deve funcionar da seguinte maneira:

# 1. Meta do dia e limite de vendas(for)
# A loja tem uma meta diária de R$200,00.
# O caixa pode registrar no máximo 10 vendas no dia.
vendas = 0
total_dodia = 0.0
encerrar = False

for venda in range (10): #O caixa pode registrar no máximo 10 vendas no dia. 
    print('Nova venda'.upper())
    produto = input('Digite o nome do produto: ')

    while True: 
        valor = float(input('Digite o valor do produto: R$'))                  
        if valor < 0:
            print('Valor inválido! Digite novamente.')
        elif valor == 0:
            encerrar = True
            break
        else:
            break

    if encerrar:
        break

               #Classificação de cada venda
    if valor >= 100:
        print('Venda grande! Desconto de 10% aplicado.')
        total_dodia = total_dodia + (valor * 0.9)
    elif valor >= 50 and valor < 100:
        print('Venda média! Sem desconto.')
        total_dodia = total_dodia + valor
    else:
        print('Venda pequena! Sem desconto.')
        total_dodia = total_dodia + valor

    vendas = vendas + 1

print('Caixa encerrado!'.upper())
print(f'Quantidade de vendas registradas: {vendas}')
print(f'Total arrecadado no dia: R${total_dodia:.2f}')

                 #Encerramento do dia
if total_dodia >= 200:
    print('Meta de R$ 200 atingida!')
else:
    print(f'Meta diária não atingida. faltaram R${200 - total_dodia:.2f}')

'''A ideia geral: percorrer até 10 vendas, validar o valor, classificar 
(>= 100, >= 50 ou menor) e fechar o caixa com o resumo da meta.

O que precisava de ajuste: float em vez de int, repetir a leitura quando 
valor < 0, sair do for ao digitar 0, usar >= 200 na meta e fazer 200 - total_dodia
 quando faltar dinheiro.'''