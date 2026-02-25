def calcular_metricas(custo, preco):
    lucro = preco - custo
    margem = (lucro / preco * 100) if preco > 0 else 0
    return lucro, margem

print("||| ANALISADOR DE MARGEM DE SOBREVIVÊNCIA |||")

#Inserção de dados:
nome_produto = input("Qual o nome do produto? ")
custo_produto = float(input(f"Qual o custo para fabricar/comprar o '{nome_produto}'?(Ex: 12000) "))
preco_venda = float(input("Por quanto você planeja vender?"))

#Calculando a margem real:
lucro_real, margem_real = calcular_metricas(custo_produto, preco_venda)

print("\n||| RELATÓRIO OFICIAL |||")
print(f"Produto: {nome_produto}")
print(f"Lucro Líquido: R$ {lucro_real:.2f}")
print(f"Margem: {margem_real:.1f}%")

if lucro_real <= 0:
    print("ALERTA: Você está pagando para trabalhar. Aumente o preço ou corte o custo!")
else:
    print("STATUS: Produto viável e lucrativo.")