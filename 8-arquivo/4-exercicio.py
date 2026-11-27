from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class Fornecedores:
    nome: str
    email: str
    telefone: str
    endereço: str

lista_fornecedores = []

arquivo = 'dados_fornecedores.csv'

with open(arquivo,'r') as arquivo_fornecedores:
    for linha in arquivo_fornecedores:
        nome,email,telefone,endereço =  linha.strip().split(',')
        lista_fornecedores.append(Fornecedores(
            nome=nome,
            email=email,
            telefone=telefone,
            endereço=endereço
        ))

print('\nExibindo dados dos fornecedores: ')
for fornecedor in lista_fornecedores:
    print(f'Nome: {fornecedor.nome}')
    print(f'email: {fornecedor.email}')
    print(f'telefone: {fornecedor.telefone}')
    print(f'endereço: {fornecedor.endereço}')
    print('==========================')