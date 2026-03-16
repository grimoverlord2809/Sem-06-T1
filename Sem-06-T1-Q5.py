# Você é dono de uma loja que vende roupas. Sua política é de dar desconto para quem compra à vista, vender pelo preço de etiqueta para quem paga em 5 vezes e cobrar jutos de quem comprar em 10 vezes. Escreva um programa que leia o valor de uma compra e imprima três valores, todos com até duas casas decimais:

# Valor para pagamento à vista, com desconto de 9%.
# Valor da prestação para pagamento em 5 vezes, sem desconto nem juros.
# Valor da prestação para pagamento em 10 vezes, com 17% de juros.

# entrada dados
def ler_valor_compra():
    valor_compra = float(input("Digite o valor da compra: "))
    return valor_compra 
# processamento dados
# calcular valor para pagamento à vista, com desconto de 9%
def calcular_valor_a_vista(valor_compra):
    valor_a_vista = valor_compra * 0.91
    return valor_a_vista
# calcular valor da prestação para pagamento em 5 vezes, sem desconto nem juros
def calcular_valor_5_vezes(valor_compra):
    valor_5_vezes = valor_compra / 5
    return valor_5_vezes
# calcular valor da prestação para pagamento em 10 vezes, com 17% de juros
def calcular_valor_10_vezes(valor_compra):
    valor_10_vezes = (valor_compra * 1.17) / 10
    return valor_10_vezes
# saída dados
# exibir os valores calculados com até duas casas decimais
def exibir_resultados(valor_a_vista, valor_5_vezes, valor_10_vezes):
    print(f"Valor à vista: {valor_a_vista:.2f} com desconto de 9%")
    print(f"Valor em 5 vezes: {valor_5_vezes:.2f} sem desconto nem juros")
    print(f"Valor em 10 vezes: {valor_10_vezes:.2f} com 17% de juros")
# função principal
def main():
    valor_compra = ler_valor_compra()
    valor_a_vista = calcular_valor_a_vista(valor_compra)
    valor_5_vezes = calcular_valor_5_vezes(valor_compra)
    valor_10_vezes = calcular_valor_10_vezes(valor_compra)
    exibir_resultados(valor_a_vista, valor_5_vezes, valor_10_vezes)
if __name__ == "__main__":
    main()