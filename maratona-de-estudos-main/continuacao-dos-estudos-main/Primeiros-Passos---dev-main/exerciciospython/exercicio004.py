#faça um programa que leia algo pelo teclado e mostre na sua tela o seu tipo primitivo e todas as suas informaçoes possiveis sobre ele.

#isalpha() → letras
#isnumeric() → números
#isalnum() → letras + números
#islower() → minúsculo
#isupper() → maiúsculo
#isspace() → espaço
#isdigit() → numero simples 0 a 9
# n = é um objeto, todo objeto tem caracteristicas e realiza funcionalidades, sao metodos 

n = input('Digite algo: ')

print('Seu tipo primitivo é:', type(n))

print('É alfabético?', n.isalpha())
print('É um número?', n.isnumeric())
print('É uma letra e um número?', n.isalnum())
print('Está em maiúsculo?', n.isupper())
print('Está em minúsculo?', n.islower())
print('Tem espaço?', n.isspace())
print('Éstá capitalizada? ', n.istitle())


