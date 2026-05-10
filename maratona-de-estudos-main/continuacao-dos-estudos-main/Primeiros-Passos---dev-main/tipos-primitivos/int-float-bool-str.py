# int = 7, 6 e 5, numeros inteiros
# float = 7.5 8.2 ou 2.00 = numeros reais ou flutuantes 
# bool = dois tipos, True ou false
#str = 'olá' ou '7.5' e '7' ou '' str vazia, palavra ou numero se tiver com aspas ou seja sera uma string uma frase

n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
s = n1 + n2
#print('A soma entre ' ,n1 , ' e ',n2 , f' é: {s}') modo antigo 
print('A soma entre ' f'{n1} e {n2} é: {s}') # modo atual


