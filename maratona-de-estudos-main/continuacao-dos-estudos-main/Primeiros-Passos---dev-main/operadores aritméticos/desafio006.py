#Crie um algoritmo que leia um numero e mostre o seu dobro, triplo e raiz quadrada

import math

n = int(input('Digite um número: '))
d = n * 2
t = n * 3
r = math.sqrt(n)
print(f'O dobro do número é {d}\n seu triplo é {t}\n e sua raiz é {r:.2f}')



