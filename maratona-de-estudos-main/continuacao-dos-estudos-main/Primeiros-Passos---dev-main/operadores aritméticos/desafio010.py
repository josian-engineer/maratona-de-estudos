#Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar
#considere US$1.00 = R$3.27

dinheiro = float(input(' Quanto dinheiro na carteira você tem? '))
dolar = dinheiro / 3.27
print(f'Voce pode comprar {dolar:.2f} de USD')