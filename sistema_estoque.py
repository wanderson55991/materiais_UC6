from typing import Match
from unittest import case


produtos = []
# criando uma lista vazia

sair = False 
# variavel auxilia para o loop principal 

# Repirta enquanto sair é igual a flase 

while sair == False:
    print("-"*20)
    print("1- lista de produtos")
    print("2-cadastrar um novo produto")
    print("3-deletar um produto")
    print ("0- sair do sistema")
    # pedir para a pessoa digitar a opção 
    opcao = input ("sua opção: ")
    Match opcao:

        case '0':

            sair = True

        case '1':
            for p in produtos:
                print(p)
            print ("#"*30)
