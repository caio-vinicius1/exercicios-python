# Defina um número secreto no código (por exemplo, 7). Use while True para pedir palpites
# ao usuário:
# • Se errar, diga se o palpite foi maior ou menor que o número secreto.
# • Se acertar, mostre uma mensagem de parabéns e use break para sair do laço.
# • Bônus: conte quantas tentativas foram necessárias
print('Descubra o número secreto:')
c = 0
secreto = 7
while True:
    c = c + 1
    palpite = int(input('Qual o seu papite? '))
    if palpite > secreto:
        print('Você errou! Seu palpite foi maior que o número secreto.')
    elif palpite < secreto:
        print('Você errou! Seu palpite foi menor que o número secreto.')
    else:
        break
print(f'Parabéns você acertou! Número secreto: {secreto}')
print(f'Você realizou {c} tentativas.')
