# Desafio: o porteiro da montanha-russa está fazendo besteira
# Este código foi escrito por outra pessoa e tem 3 erros de lógica.
# Ele roda sem mensagem de erro, mas responde errado.
#
# As regras do parque:
# - Quem tem menos de 120 cm não entra, mesmo com passe VIP: "barrado"
# - Menor de 12 anos sem um adulto junto: "precisa de um adulto"
# - Quem pode entrar e tem passe VIP: "fila rápida"
# - Quem pode entrar e não tem passe VIP: "fila normal"
#
# Sua missão, ANTES de rodar:
# para cada erro, anote aqui uma pessoa que o porteiro trata errado
# (altura, idade, com adulto, VIP) e o que ela deveria ouvir.
#   Vítima 1:
#   Vítima 2:
#   Vítima 3:
# Depois rode com as suas vítimas e conserte o código.
#
# Fonte: https://docs.python.org/pt-br/3/library/stdtypes.html#boolean-operations-and-or-not

altura = int(input('Altura em cm: '))
idade = int(input('Idade: '))
adulto = input('Está com um adulto? (s/n) ')
vip = input('Tem passe VIP? (s/n) ')

# if vip == 's':
#     print('fila rápida')
# elif altura <= 120:
#     print('barrado')
# elif idade < 12 or adulto == 'n':
#     print('precisa de um adulto')
# else:
#     print('fila normal')

if altura < 120:
    print('barrado')
else:
    if idade >= 12:
        if vip == 's':
            print('fila rapida')
        else:
            print('fila normal')
    else:
        if adulto == 's':
            if vip == 's':
                print('fila rapida')
            else:
                print('fila normal')
        else:
            print('precisa de um adulto')
