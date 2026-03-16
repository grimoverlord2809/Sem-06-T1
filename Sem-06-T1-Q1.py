# Escreva um programa que leia um nome pelo teclado e informe quantos caracteres o nome possui.

# entradas dados 

def nome():
    nome = input("Digite um nome: ")
    return nome

# processamento dados
def contar_caracteres(nome):
    quantidade_caracteres = len(nome)
    return quantidade_caracteres
# saída dados
def exibir_resultado(quantidade_caracteres):
    print(f"O nome possui {quantidade_caracteres} caracteres.") 
# função principal
def main():
    nome_usuario = nome()
    quantidade_caracteres = contar_caracteres(nome_usuario)
    exibir_resultado(quantidade_caracteres) 

if __name__ == "__main__":
    main()