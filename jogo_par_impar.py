# Criando as variaveis para o Jogo
jogador1 = int(input("Informe um numero: "))
jogador2 = int(input("Informe um numero: "))

# Operadores matemáticos
# Somar + ex: 1+1 = 2
# Incrementar += 1 ex: idade += 1 
# Subtração - ex: 3-2= 1
# Decrementro -= ex: idade -= 1 
# Multiplicação *
# Divisão / 
# Modulo % - ex: 3%2 = 1 (sempre tras o resto)

numero = jogador1 + jogador2 
# Numero diferente !=
# Logica - if e else 
if numero %2 != 0:
    print("Impar ganhou")
else:
    print("Par ganhou")