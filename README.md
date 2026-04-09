# 📘 Trabalho Prático 3 — Problema do Carteiro Chinês

**Equipe:**
- João Vítor Silva
- Antonio Davi
- Pablo Dornelles

---

# 📌 Descrição

Este trabalho consiste na resolução do **Problema do Carteiro Chinês** em um **dígrafo ponderado**, com foco na obtenção de um **circuito euleriano** de custo mínimo.

A solução foi dividida em duas partes:

1. **Eulerização manual do grafo**
2. **Implementação do algoritmo de Hierholzer**

---

# 🔧 Eulerização do Grafo

Inicialmente, foi analisado o grafo fornecido na figura do trabalho, realizando:

- cálculo do grau de entrada e saída de cada vértice
- identificação dos vértices desbalanceados

Para cada vértice foi utilizado:

delta(v) = grau_saida - grau_entrada


A partir disso:

- vértices com `delta(v) > 0` possuem excesso de saída
- vértices com `delta(v) < 0` possuem excesso de entrada

Para balancear o grafo, foram adicionadas arestas correspondentes a caminhos mínimos entre os vértices desbalanceados, resultando na repetição de algumas arestas.

O grafo final foi construído no arquivo:


dados/entrada_eulerizada.txt


Após a eulerização, todos os vértices passaram a satisfazer:


grau de entrada = grau de saída


Garantindo, assim, a existência de um **circuito euleriano**.

---

# 💻 Implementação

O programa foi desenvolvido em **Python** e realiza:

- leitura do grafo eulerizado
- construção do dígrafo ponderado
- cálculo dos graus de entrada e saída
- verificação de balanceamento
- execução do algoritmo de Hierholzer
- geração do circuito euleriano
- cálculo do custo total do percurso

---

# ▶️ Como Executar

Na raiz do projeto, execute:

```bash
python src/main.py
```

Certifique-se de que o arquivo abaixo existe:

```
dados/entrada_eulerizada.txt
```

---

# 📊 Saída Esperada

O programa exibe:

- graus de entrada e saída de cada vértice
- confirmação de balanceamento do grafo
- circuito euleriano encontrado
- custo total do circuito

Exemplo:

```
Graus dos vértices:
V0 -> saída: 2, entrada: 2
...

Grafo está balanceado

Circuito Euleriano:
0 -> 4 -> 3 -> 1 -> ...

Custo total: 10
```

## Apresentação em Vídeo

[Assista à apresentação do projeto aqui]()

# Projeto3_Grafo
