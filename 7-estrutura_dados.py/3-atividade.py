from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class Cliente:
    nome: str
    idade: float
    telefone: str
    endereco: str

    # Função dentro da classe.
    def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'Idade: {self.idade}')
        print(f'Telefone: {self.telefone}')
        print(f'Endereço: {self.endereco}')
        print('='*30)

    # Função somente para enviar e-mails.
    def idade_paciente(self):
        print(f'Nome: {self.nome}')
        print(f'Idade: {self.idade}')
        print('='*30)

    # Função somente para enviar Whatszapp.
    def telefone_paciente(self):
        print(f'Nome: {self.nome}')
        print(f'Telefone: {self.telefone}')