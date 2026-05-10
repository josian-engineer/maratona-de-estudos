# + = soma
# - = subtração
# * = multiplicação
# / = Divisão
# ** = potencia
# // Divisão inteira
# % = resto da divisão

# Ordem de Precedência(o que vem primeiro)

# 1 ()
# 2 **
# 3 * / // duas barras é divisao inteira % -> resto da divisão
# 4 + -

#OBS = Quando for usar variável é para precisar 
# desse valor depois se for so para imprimir o resultado entao faça assim igual enbaixo
# para formatar duas casas na divisão utilizo ao lado da variavel :(dois pontos) . (um ponto) e 
# quantas casas no caso 2
# :.2f se fosse mais casas ai colaria 3 por exemplo
#para continuar na linha e continuar na mesma linha utiliza-se depois de colocar virgula usa end=''
#utiliza-se para quebrar linha contra barra n, \n

n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
s = n1 + n2
m = n1 * n2
d = n1 / n2
di = n1 // n2
e = n1 ** n2

#utilizando a quebra de linha com o contra \n

print(f'A soma é  {s}\nO produto é {m}\nA divisão é {d:.2f} ')
print(f'Divisão inteira {di}\n potência {e}')


#utilizando - se end='' para continuar na mesma linha mesmo com dois prints

print(f'A soma é {s} O produto é {m} A divisão é {d:.2f} ', end='')
print(f'A divisão inteira é {di} potência {e}')










