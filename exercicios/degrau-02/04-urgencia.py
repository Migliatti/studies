pedido = input("qual é o pedido? ")
dias = int(input(f'quantos dias para entregar o {pedido}? '))
importancia = int(input(f'qual é a importância do {pedido} (1 a 5)? '))

if dias < 0:
    print('atrasado')
elif dias <= 2 or importancia >= 4:
    print('urgente')
else:
    print('normal')