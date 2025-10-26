#AULA 5
p = int(input("Digite a posição da porta (0 ou 1):"))
r = int(input("Digite a posição da porta (0 ou 1):"))

if p==0 and r==0:
  print("C")
elif p==0 and r==1:
    print("C")
elif p==1 and r==1:
  print("A")
else:
  print("B")

#Desafio
p2 = int(input("Digite a posição da portinha P (0 ou 1): "))
r2 = int(input("Digite a posição da portinha R (0 ou 1): "))
q2 = int(input("Digite a posição da portinha Q (0 ou 1): "))

if p2 == 0:
    caminho2 = "C"
elif p2 == 1 and r == 0:
    caminho2 = "B"
else:
    caminho2 = "A"

if q2 == 1:
    caminho2 += "D"

print("Caminho:", caminho2)


#AULA 6
def calcula_idade_maior(idade_monica, idade_filho1, idade_filho2):
  idade_filho3 = idade_monica - idade_filho1 - idade_filho2

  idade_maxima = max(idade_filho1, idade_filho2, idade_filho3)

  return idade_filho3, idade_maxima

calcula_idade_maior(68, 12, 30)

#Desafio
def maior_livro(p1, p2, p3, p4, p5):
    return max(p1, p2, p3, p4, p5)

p1 = int(input("Digite o número de páginas do 1º livro: "))
p2 = int(input("Digite o número de páginas do 2º livro: "))
p3 = int(input("Digite o número de páginas do 3º livro: "))
p4 = int(input("Digite o número de páginas do 4º livro: "))
p5 = int(input("Digite o número de páginas do 5º livro: "))

print("O maior número de páginas é:", maior_livro(p1, p2, p3, p4, p5))
