from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class fornecedores:
    nome: str
    email: str
    telefone: str
    endereço: str

QUANTIDADE_FORNECEDORES = 3

lista_fornecedores = []

for i in range(QUANTIDADE_FORNECEDORES):
    novo_fornecedor = fornecedores(
        nome = input('Digite o nome do fornecedor: '),
        email= input('Digite o email do fornecedor:'),
        telefone= input('Digite o telefone do fornecedor:'),
        endereço= input('Digite o endereço do fornecedor:')
    )
    lista_fornecedores.append(novo_fornecedor)

arquivo = 'dados_fornecedores.csv'
with open(arquivo, 'w') as arquivo_fornecedores:
    for fornecedor in lista_fornecedores:
        arquivo_fornecedores.write(f'{fornecedor.nome}, {fornecedor.email}, {fornecedor.telefone}, {fornecedor.endereço}\n')

print('Fornecedor salvo com sucesso!')
    