#AULA 1

print("\nI Competição de Programação da Start")

ano = "II"
print(ano, "Competição de Programação da Start\n")

print(f"{ano} Competição de Programação da Start\n")

#AULA 2
livro_ficcaoR = 10
livro_nficcaoR = 8
livro_infantilR = 6

pontos_rodrigo = livro_ficcaoR + livro_nficcaoR + livro_infantilR
print(f"Os pontos totais do Rodrigo são: {pontos_rodrigo}\n")
 
#Desafio
livro_ficcaoA = 2
livro_infantilA = 5

pontos_ana = livro_ficcaoA + livro_infantilA
print(f"Os pontos totais do Ana são: {pontos_ana}\n")

pontos_somados = livro_ficcaoA + livro_infantilA + livro_ficcaoR + livro_nficcaoR + livro_infantilR
print(f"Os pontos totais dos dois juntos são: {pontos_somados}\n")

#AULA 3
total_figurinhas = int(input("Digite o total de figurinhas: "))
numero_amigos = int(input("Digite o número de amigos: "))

figurinhas_amigos = total_figurinhas // (numero_amigos + 2)
figurinhas_joao = 2 * figurinhas_amigos

print(f"João recebeu {figurinhas_joao} figurinhas.\n")

#Desafio
total_figurinhas = int(input())
numero_amigos = int(input())
extras = int(input())

total_real = total_figurinhas + extras
x = total_real // (numero_amigos + 2)

joao = 2 * x
print(joao)

#AULA 4
numero_alunos = int(input("Digite a quantidade de alunos: "))
numero_monitores = int(input("Digite a quantidade de monitores: "))
resposta_positiva = "Pode ir"
resposta_negativa = "Não pode ir"

if numero_alunos + numero_monitores <= 50:
  print(resposta_positiva)
else:
  print(resposta_negativa)

#Desafio
numero_alunos = int(input())
numero_monitores = int(input())

professores = 8

total_pessoas = numero_alunos + numero_monitores + professores

if total_pessoas <= 30:
    print("S")
else:
    print("N")

