
def calcular_final(valor):
    if valor >= 200.00:
        return valor * 0.85
    elif valor >= 100.00:
        return valor * 0.90
    else:
        return valor 

try:
    valor = float(input("Digite o valor da compra: ")) 
    valor_final = calcular_final(valor)
    resumo = {"original": valor, "final": valor_final} 
    print(f"Resumo da compra: Valor original: R$ {resumo['original']:.2f}, Valor final: R${resumo['final']:.2f}")
    
except ValueError:
    print("Valor inválido. Por favor, insira um número válido.")