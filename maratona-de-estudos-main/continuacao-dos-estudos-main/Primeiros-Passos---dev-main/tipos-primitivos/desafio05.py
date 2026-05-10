#faça um programa que leia algo pelo teclado e mostre na sua tela o seu tipo primitivo
#isalpha() → letras
#isnumeric() → números
#isalnum() → letras + números
#islower() → minúsculo
#isupper() → maiúsculo
#isspace() → espaço
#isdigit() → numero simples 0 a 9

n = input('Digite algo: ')

print(type(n))
print('É número?', n.isnumeric())
print('É uma letra?', n.isalpha())
print('É número simples?', n.isdigit())
print('É uma letra ou um número? ', n.isalnum())
print('É uma letra minuscula? ', n.islower())
print('É uma letra maiúscula? ', n.islower())
print('Tem espaço? ', n.isspace())
print('Só tem letras maiuscúlas? ')




