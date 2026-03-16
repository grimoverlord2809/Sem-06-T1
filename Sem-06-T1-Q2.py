# Escreva um programa que leia um único caractere pelo teclado e informe o código numérico correspondente ao caractere lido.

# ler numeros, letras, simbolos, etc.

# entrada dados
def ler_caractere():    
    caractere = input("Digite um caractere: ")
    return caractere
# processamento dados
def obter_codigo(caractere):
    codigo = ord(caractere)
    return codigo   
# saída dados
def exibir_codigo(caractere, codigo):
    print(f"Código numérico do caractere '{caractere}' = {codigo}")  
    
def main():
    caractere = ler_caractere()
    codigo = obter_codigo(caractere)
    exibir_codigo(caractere, codigo)

if __name__ == "__main__":
    main()