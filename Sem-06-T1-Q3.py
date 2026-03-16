# Escreva um programa que leia o tempo de duração de um evento em uma fábrica expresso em segundos. Calcule e exiba esse tempo em horas, minutos e segundos (HH:MM:SS).
# entradas dados
# ler tempo em segundos
def ler_tempo():
    tempo_segundos = int(input("Digite o tempo de duração do evento em segundos: "))
    return tempo_segundos

# processamento dados 
# converter tempo em segundos para horas, minutos e segundos  
def converter_tempo(tempo_segundos):
    horas = tempo_segundos // 3600
    minutos = (tempo_segundos % 3600) // 60
    segundos = tempo_segundos % 60
    return horas, minutos, segundos

# saída dados 
# exibir tempo no formato HH:MM:SS
def exibir_tempo(horas, minutos, segundos):
    # formatar a saída para exibir horas, minutos e segundos com dois dígitos
    print(f"Tempo de duração do evento: {horas:02d}:{minutos:02d}:{segundos:02d}")

# função principal
# ler tempo em segundos, converter para horas, minutos e segundos, e exibir o resultado      
def main():
    tempo_segundos = ler_tempo()
    # converter tempo em segundos para horas, minutos e segundos
    horas, minutos, segundos = converter_tempo(tempo_segundos)
    # exibir tempo no formato HH:MM:SS
    exibir_tempo(horas, minutos, segundos)

if __name__ == "__main__":
    main()