produtos = []
total = 0.0

for i in range(3):
    nome = input("Nome do produto: ").strip()
    try:
        preco = float(input("Preço do produto: "))
        produtos.append({"nome": nome, "preco": preco})
    except ValueError:
        print("Preço inválido. Por favor, insira um número válido.")

for item in produtos: 
    print(f"Produto: {item['nome']}, Preço: R$ {item['preco']:.2f}")
    total += item['preco'] 

print(f"Total da compra: R$ {total:.2f}")
