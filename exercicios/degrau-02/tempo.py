# O programa pergunta há quantos dias um pedido está esperando. Se forem 3 dias ou mais, mostra urgente. Se não, mostra normal

dias = int(input('Quantos dias o pedido esta esperando? '))

if dias >= 3:
    print('estado do pedido: urgente')
elif dias >= 0:
    print('estado do pedido: normal')
else:
    print('valor inválido')