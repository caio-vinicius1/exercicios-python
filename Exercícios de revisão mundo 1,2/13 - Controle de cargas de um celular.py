# Crie um programa para registrar cargas realizadas em um celular ao
# longo de até 8 ciclos de recarga no dia.
meta_diaria = 0
cargas_validas = 0
for c in range(8):
    print(f'Registro {c+1}')
    local_carga = str(input('Qual o local da carga? '))
    quantidade_carga = int(input('Qual a quantidade de carga adicionada? '))
    while True:
        while quantidade_carga < 0:
            print('Digito inválido! Digite novamente:')
            quantidade_carga = int(input('Qual a quantidade de carga adicionada? '))
        break
    if quantidade_carga == 0:
        break
    cargas_validas = cargas_validas + 1
    # Carga grande
    if quantidade_carga >= 30:
        meta_diaria = meta_diaria + quantidade_carga
        meta_diaria = meta_diaria + 5
        print('Carga grande! Bônus de 5% de carga🎁')
        # Carga média
    elif  15 <= quantidade_carga <= 29:
        meta_diaria = meta_diaria + quantidade_carga
        print('Carga média!')
        # Carga pequena
    else:
        meta_diaria = meta_diaria + quantidade_carga
        print('Carga pequena!')


print('========RESULTADOS=======')

print(f'Quantidade de cargas válidas registradas: {cargas_validas}')
print(f'Total percentual acumulado: {meta_diaria}')

# Condições
if meta_diaria >= 100:
    print(f'meta diária de 100% de carga atingida!😎')
else:
    print(f'Meta diária de carga não atingida!😒\nFaltam {100 - meta_diaria}')
