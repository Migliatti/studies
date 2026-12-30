# Exercício 2: dez pedidos e uma contagem
# Fonte: https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements
#
# Cada número da lista é quantos dias faltam para entregar um pedido.
# Para cada um, o programa mostra uma frase com os dias que faltam e a situação:
#   - prazo que já passou (negativo): atrasado
#   - até 2 dias: urgente
#   - o resto: normal
# No fim, mostra uma única vez quantos são urgentes.
# Atrasado não entra na contagem de urgentes.
#
# Antes de rodar, escreva aqui quantos urgentes você espera e a confiança
# (certeza, acho ou chute): Espero 4 urgentes, tenho certeza que sera essa quantidade
#

prazos = [5, 0, -1, 2, 9, 1, 3, -4, 2, 7, 2]
cont_urg = 0
cont_atr = 0

for prazo in prazos:
    if prazo < 0:
        print(f'Já se passou {prazo * -1} dias do prazo: atrasado')
        cont_atr = cont_atr + 1
    elif prazo <= 2:
        print(f'Falta {prazo} dia(s) para o prazo: urgente')
        cont_urg = cont_urg + 1
    else:
        print(f'Falta {prazo} dias pro prazo: normal')

print(f'Existe {cont_urg} pedidos urgentes!')
print(f"Existe {cont_atr} pedidos atrasados!")