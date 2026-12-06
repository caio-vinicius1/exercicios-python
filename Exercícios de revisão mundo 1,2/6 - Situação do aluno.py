# Peça a média de um aluno e mostre:
# • "Aprovado" se for 7 ou mais
# • "Recuperação" se estiver entre 5 e 6.9
# • "Reprovado" se for menor que 5
media = float(input('Qual a média do aluno:'))
if media == 7 or media > 7:
    print('APROVADO!')
elif media >= 5:
    print('RECUPERAÇÃO!')
else:
    print('REPROVADO!')
