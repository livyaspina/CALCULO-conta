import time

p = int(input('Primeiro valor: '))
s = int(input('Segundo valor: '))
#time.sleep(2)
opcao = 0 
while opcao != 5:
    print('''
OPÇÕES

   [1] SOMAR
   [2] MULTIPLICAR
   [3] MAIOR
   [4] NOVOS NÚMEROS
   [5] SAIR DO PROGRAMA
   ''')
   
opcao = int(input("Qual a sua opção? "))   
if opcao == 1:
    soma = p + s
    print('A soma de {} + {} = {}'.format(p, s, soma))
elif opcao == 2:
    soma = p * s
    print('A multiplicação de {} X {} = {}'.format(p, s, soma))
elif opcao == 3:
    if p > s:
        maior = p
        
elif opcao == 4:
    
elif opcao == 5:
    time.sleep(2)
    print('Fim do programa, volte sempre')
else:
    print('Opção inválida, tente novamente!')
    


  

