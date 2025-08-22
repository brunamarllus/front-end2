# Altura e gênero de 15 pessoas

maior_altura = 0
menor_altura = float("inf")
soma_altura_masc = 0
qtd_masc = 0
qtd_fem = 0

for i in range(1, 16):
    print(f"\n--- Pessoa {i} ---")
    altura = float(input("Digite a altura (em metros): "))
    genero = input("Digite o gênero (M para Masculino / F para Feminino): ").strip().upper()

    # Atualiza maior e menor altura
    if altura > maior_altura:
        maior_altura = altura
    if altura < menor_altura:
        menor_altura = altura

    # Contagem e soma
    if genero == "M":
        soma_altura_masc += altura
        qtd_masc += 1
    elif genero == "F":
        qtd_fem += 1
    else:
        print("Gênero inválido! Considerando como não registrado.")

# Resultados
print("\n RESULTADOS ")
print(f"A maior altura do grupo: {maior_altura:.2f} m")
print(f"A menor altura do grupo: {menor_altura:.2f} m")

if qtd_masc > 0:
    media_masc = soma_altura_masc / qtd_masc
    print(f"A média de altura dos homens: {media_masc:.2f} m")
else:
    print("Não foi registrada nenhuma pessoa do gênero Masculino.")

print(f"Número de pessoas do gênero Feminino: {qtd_fem}")
