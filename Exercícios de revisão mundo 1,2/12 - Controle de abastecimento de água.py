# Criar um programa simples para registrar abastecimento de um reservatório
# ao longo de até 8 etapas no dia.

         # Limite de etapas
# O programa deve rodar no máximo 8 vezes.
# A meta diária de água armazenada é de 500 litros.
total_dia = 0
abastecimentos = 0
for c in range (8):
    print(f'{c+1}° Abastecimento')
    origem = str(input('Qual a origem da água? '))

    while True:
        quantidade = int(input('Qual a quantidade em litros? '))
        if quantidade < 0:
            print('Valor inválido!')
        elif quantidade == 0:
            break
        else:
            break
    if quantidade == 0:
        break

            # Classificação de cada abastecimento.
    if quantidade >= 100:
        print('Carga grande! Acréscimo de +15 litros de bônus.')
        total_dia = total_dia + quantidade + 15
    elif 40 <= quantidade < 100:
        print('Carga média! Sem bônus.')
        total_dia = total_dia + quantidade
    else:
        print('Carga pequena! Sem bônus.')
        total_dia = total_dia + quantidade

    abastecimentos = abastecimentos + 1

print(f'Abastecimentos válidos registrados:{abastecimentos}')

print(f'total de litros acumulados {total_dia}')

if total_dia >= 500:
    print('Meta diária de 500L atingida!')

else:
    print(f'Meta não atingida. Faltam {500 - total_dia}')


