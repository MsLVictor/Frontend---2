# Desenvolva um programa que colete dados da altura e o gênero (Masculino ou
# Feminino) de 15 pessoas e apresente os seguintes resultados:

# - A maior e a menor altura do grupo; OK
# - A média de altura das pessoas do gênero Masculino; OK
# - O número de pessoas do gênero Feminino. OK

# Para o desenvolvimento da atividade o aluno deve utilizar a linguagem de
# programação Python.

# Após o término da atividade, o aluno deve disponibilizar o link do seu github com a
# resposta.

lista_altura = []
aux = 5
masc = 0
fem = 0 

lista_altura_M = []
lista_altura_F = []


maior_altura = 0
menor_altura = 0



for i in range(aux):
        
        genero = input("Qual é o seu gênero? (M/F) ").upper()

        while genero not in ["M", "F"]:
                print("Entrada inválida! Tente novamente, Digite M ou F.")
                genero = input("Qual é o seu gênero? (M/F) ")

        if (genero == "M"):
                masc = masc + 1
                altura = float(input("Olá, qual a sua altura? EX 1.80 "))
                lista_altura_M.append(altura)
                lista_altura.append(altura)
                soma_alt_m = sum(lista_altura_M)
                media_alt_m = soma_alt_m / masc
        elif(genero == "F"):
                fem = fem + 1
                altura = float(input("Olá, qual a sua altura? EX 1.80 "))
                lista_altura_F.append(altura)
                lista_altura.append(altura)
                soma_alt_f = sum(lista_altura_F)
                media_alt_f = soma_alt_f / fem
        
                



maior_altura = max(lista_altura)
menor_altura = min(lista_altura)

print("a maior altura é: ", maior_altura)
print("a menor altura é: ", menor_altura)
    
print("tem ", masc, "Homens, e a Média de altura dos Homens desse grupo são: ", media_alt_m)
print("A quantidade de Mulheres é: ", fem)