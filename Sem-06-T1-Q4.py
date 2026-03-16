# Escreva um programa/algoritmo que leia 5 (cinco) números inteiros e escreva na tela:

# o maior número lido;
# o menor número lido;
# a média aritmética dos números lidos.

# entrada dados
def ler_numeros():
    numeros = []
    for i in range(5):
        numero = int(input(f"Digite o {i+1}º número inteiro: "))
        numeros.append(numero)
    return numeros
# processamento dados

# calcular o maior número, o menor número e a média aritmética dos números lidos
def calcular_maior(numeros):
    maior = max(numeros)
    return maior

# calcular o menor número, o menor número e a média aritmética dos números lidos
def calcular_menor(numeros):
    menor = min(numeros)
    return menor

# funcao calcular a média aritmética dos números lidos
def calcular_media(numeros):
    media = sum(numeros) / len(numeros)
    return media
# saída dados

# funcao exibir o maior número, o menor número e a média aritmética dos números lidos
def exibir_resultados(maior, menor, media):
    print(f"Maior número: {maior}")
    print(f"Menor número: {menor}")
    print(f"Média aritmética: {media:.2f}")


# funcao principal    
# formatar a saída para exibir a média com duas casas decimais
def main():
    numeros = ler_numeros()
    maior = calcular_maior(numeros)
    menor = calcular_menor(numeros)
    media = calcular_media(numeros)
    exibir_resultados(maior, menor, media)
    
if __name__ == "__main__":
    main()