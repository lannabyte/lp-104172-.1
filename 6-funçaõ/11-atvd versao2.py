import os
os.system('cls')

notas = []

for i in range(3):
   nota = float(input(f"Digite a {i+1}ª nota: "))
   notas.append(nota)

def calcular_media():
   media = sum(notas) / 3

   print("\nAs três notas são:", notas)
   print("A média do aluno é:", media)

calcular_media()