import os
os.system('cls')

notas = []

for i in range(3):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota)

def calcular_media(notas):
    media = sum(notas) / 3
    return media

media = calcular_media(notas)

print("A média do aluno é:", media)