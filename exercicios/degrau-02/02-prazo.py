# Exercício: prazo do pedido
# O programa pergunta quantos dias faltam para o prazo de um pedido.
# - Se o prazo já passou (número negativo), mostra: atrasado
# - Se faltam 2 dias ou menos (inclusive 0), mostra: urgente
# - Se faltam mais de 2 dias, mostra: normal
#
# Antes de rodar, escreva aqui o que você acha que vai aparecer
# e quanto confia (certeza, acho ou chute):
#   2  -> urgente
#   3  -> normal
#   0  -> urgente
#
# Fonte: https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements

dias = int(input('Quantos dias faltam para o pedido? '))

if dias < 0:
    print('atrasado')
elif dias <= 2:
    print('urgente')
else:
    print('normal')