# Documentação — Semana 06, Turma 01

**Por:** Valdeney Sousa Amaral (catce.2026111mtds0059@aluno.ifpi.edu.br)  
**Matrícula:** 20261110059

---

## Sumário

- [Q1 — Contador de Caracteres do Nome](#q1--contador-de-caracteres-do-nome)
- [Q2 — Código Numérico de Caractere](#q2--código-numérico-de-caractere)
- [Q3 — Conversor de Tempo (segundos → HH:MM:SS)](#q3--conversor-de-tempo-segundos--hhmmss)
- [Q4 — Análise de Cinco Números Inteiros](#q4--análise-de-cinco-números-inteiros)
- [Q5 — Calculadora de Formas de Pagamento](#q5--calculadora-de-formas-de-pagamento)

---

## Q1 — Contador de Caracteres do Nome

**Arquivo:** `Sem-06-T1-Q1.py`

### Descrição

Lê um nome digitado pelo usuário e informa quantos caracteres esse nome possui, utilizando a função nativa `len()` do Python.

### Funções

| Função | Descrição |
|---|---|
| `nome()` | Solicita ao usuário que digite um nome e retorna o valor lido. |
| `contar_caracteres(nome)` | Recebe o nome e retorna a quantidade de caracteres via `len()`. |
| `exibir_resultado(quantidade_caracteres)` | Exibe na tela a quantidade de caracteres do nome informado. |
| `main()` | Função principal que orquestra a execução das demais funções. |

### Exemplo de Execução

```
Digite um nome: Valdeney
O nome possui 8 caracteres.
```

---

## Q2 — Código Numérico de Caractere

**Arquivo:** `Sem-06-T1-Q2.py`

### Descrição

Lê um único caractere (letra, número, símbolo etc.) digitado pelo usuário e exibe o seu código numérico correspondente na tabela Unicode/ASCII, utilizando a função nativa `ord()` do Python.

### Funções

| Função | Descrição |
|---|---|
| `ler_caractere()` | Solicita ao usuário que digite um caractere e retorna o valor lido. |
| `obter_codigo(caractere)` | Recebe o caractere e retorna o código numérico via `ord()`. |
| `exibir_codigo(caractere, codigo)` | Exibe na tela o caractere com seu respectivo código numérico. |
| `main()` | Função principal que orquestra a execução das demais funções. |

### Exemplo de Execução

```
Digite um caractere: A
Código numérico do caractere 'A' = 65
```

---

## Q3 — Conversor de Tempo (segundos → HH:MM:SS)

**Arquivo:** `Sem-06-T1-Q3.py`

### Descrição

Lê o tempo de duração de um evento (expresso em segundos) e o converte para o formato de horas, minutos e segundos (`HH:MM:SS`), utilizando operações de divisão inteira (`//`) e módulo (`%`).

### Funções

| Função | Descrição |
|---|---|
| `ler_tempo()` | Solicita ao usuário o tempo em segundos e retorna o valor inteiro lido. |
| `converter_tempo(tempo_segundos)` | Converte os segundos totais em horas, minutos e segundos separados. |
| `exibir_tempo(horas, minutos, segundos)` | Exibe o tempo formatado no padrão `HH:MM:SS` com dois dígitos cada. |
| `main()` | Função principal que orquestra a execução das demais funções. |

### Lógica de Conversão

$$\text{horas} = \left\lfloor \frac{\text{segundos}}{3600} \right\rfloor$$

$$\text{minutos} = \left\lfloor \frac{\text{segundos} \bmod 3600}{60} \right\rfloor$$

$$\text{segundos restantes} = \text{segundos} \bmod 60$$

### Exemplo de Execução

```
Digite o tempo de duração do evento em segundos: 3661
Tempo de duração do evento: 01:01:01
```

---

## Q4 — Análise de Cinco Números Inteiros

**Arquivo:** `Sem-06-T1-Q4.py`

### Descrição

Lê cinco números inteiros fornecidos pelo usuário e calcula e exibe:
- O **maior** número entre os cinco;
- O **menor** número entre os cinco;
- A **média aritmética** dos cinco números (exibida com duas casas decimais).

### Funções

| Função | Descrição |
|---|---|
| `ler_numeros()` | Lê 5 números inteiros em sequência e os armazena em uma lista. |
| `calcular_maior(numeros)` | Retorna o maior valor da lista utilizando `max()`. |
| `calcular_menor(numeros)` | Retorna o menor valor da lista utilizando `min()`. |
| `calcular_media(numeros)` | Calcula e retorna a média aritmética dos valores via `sum() / len()`. |
| `exibir_resultados(maior, menor, media)` | Exibe o maior, o menor e a média formatada com 2 casas decimais. |
| `main()` | Função principal que orquestra a execução das demais funções. |

### Exemplo de Execução

```
Digite o 1º número inteiro: 10
Digite o 2º número inteiro: 3
Digite o 3º número inteiro: 7
Digite o 4º número inteiro: 15
Digite o 5º número inteiro: 5
Maior número: 15
Menor número: 3
Média aritmética: 8.00
```

---

## Q5 — Calculadora de Formas de Pagamento

**Arquivo:** `Sem-06-T1-Q5.py`

### Descrição

Simula a política de pagamento de uma loja de roupas. Lê o valor total de uma compra e calcula três opções de pagamento:

| Forma de Pagamento | Regra |
|---|---|
| À vista | Desconto de **9%** (multiplica por 0,91) |
| Em 5 vezes | Sem desconto nem juros (divide por 5) |
| Em 10 vezes | Acréscimo de **17%** de juros (multiplica por 1,17 e divide por 10) |

Todos os valores são exibidos com até **duas casas decimais**.

### Funções

| Função | Descrição |
|---|---|
| `ler_valor_compra()` | Solicita ao usuário o valor da compra como número real (`float`). |
| `calcular_valor_a_vista(valor_compra)` | Aplica 9% de desconto e retorna o valor à vista. |
| `calcular_valor_5_vezes(valor_compra)` | Divide o valor por 5 e retorna o valor de cada parcela sem juros. |
| `calcular_valor_10_vezes(valor_compra)` | Aplica 17% de juros, divide por 10 e retorna o valor de cada parcela. |
| `exibir_resultados(...)` | Exibe os três valores calculados com duas casas decimais. |
| `main()` | Função principal que orquestra a execução das demais funções. |

### Exemplo de Execução

```
Digite o valor da compra: 100.00
Valor à vista: 91.00 com desconto de 9%
Valor em 5 vezes: 20.00 sem desconto nem juros
Valor em 10 vezes: 11.70 com 17% de juros
```

---

*Documentação gerada em 16/03/2026.*
