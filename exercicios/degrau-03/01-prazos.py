# Exercício 1: vários prazos de uma vez
# Fonte: https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements
#
# Cada número da lista é quantos dias faltam para entregar um pedido.
# Para cada um, o programa mostra o número e a situação:
#   - prazo que já passou (negativo): atrasado
#   - até 2 dias: urgente
#   - o resto: normal
# No fim, mostra "fim" uma única vez.
#
# Antes de rodar, escreva aqui o que você acha que vai aparecer e a confiança
# (certeza, acho ou chute): Certeza
#

prazos = [5, 0, -1, 2, 9]

for dia in prazos:
    print(f'dias que faltam: {dia}')
    if dia < 0:
        print('atrasado')
    elif dia <= 2:
        print('urgente')
    else:
        print('normal')
print('fim')

