presencas = {}
while True:
    nome = input("Digite o nome do aluno (ou 'sair'para encerrar): ").strip().lower()
    if nome == "sair":
        break
    elif nome == "":
        continue
    else:
        presencas[nome] = "presente"
        print(f"Presença registrada para o aluno {nome}")

print("Resumo de presenças:")
for nome, status in presencas.items():
    print(f"Aluno: {nome}, Status: {status}")