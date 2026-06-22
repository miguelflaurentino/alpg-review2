# LISTA 03

## ALGORITMOS E LÓGICA DE PROGRAMAÇÃO

**Prova Simulada — Revisão** | **Valor: 10,0 pontos** | **Dificuldade: 4/5**

---

### Instruções gerais

- O programa deve ser dividido em **funções específicas**; a função principal
  deve ser a `main()`, que orquestra o programa.
- Não utilizar classes nem conceitos de orientação a objetos.
- Utilizar `try/except` sempre que houver entrada de dados do usuário ou risco
  de erro.
- Onde indicado, criar **testes unitários** com pytest ou unittest.
- Cada questão integra vários conteúdos: listas, dicionários, strings, funções,
  imports, leitura de arquivos, try/except, ordenação e testes.

---

## Q1 (4,0 pontos) — Jogo “Adivinhe o Número” com Ranking Persistente

Faça um jogo em que o computador sorteia um número e o usuário tenta
adivinhá-lo. O programa deve ser separado em funções específicas, sendo a
principal a função `main()`.

### (Função específica) — Escolha da dificuldade

Solicitar o nível: **1)** Fácil (número de 1 a 50), **2)** Difícil (número de 1
a 100). Usar o módulo `random` para sortear o número secreto dentro do
intervalo escolhido. Se digitar um valor diferente de 1 e 2, encerrar. Entrada
não numérica deve ser tratada com exceção.

### (Função específica) — Dar um palpite

Solicitar um palpite ao usuário. Se for digitado algo que não seja um número
inteiro, a exceção deve ser **tratada** para não encerrar o jogo. A função deve
informar se o palpite é **maior** ou **menor** que o número secreto.

### (Função específica) — Controle do jogo

Contar quantas tentativas o usuário levou até acertar. Ao acertar, parabenizá-lo
e informar o número total de tentativas.

### (Função específica) — Ranking

Pedir o nome do jogador e salvar `nome;tentativas` no arquivo `ranking.txt`
(modo de acréscimo). Em seguida, ler o arquivo, **ordenar** os jogadores pela
menor quantidade de tentativas (melhor desempenho primeiro) e exibir o ranking
(Top 5).

---

## Q2 (3,0 pontos) — Mini Sistema de Biblioteca (Menu)

Faça um sistema de empréstimo de livros com um menu (função específica): **1)**
Listar livros, **2)** Emprestar livro, **3)** Devolver livro, **4)** Sair.

### (Função específica) — Estrutura de dados

Os livros ficam em um **dicionário** no formato `titulo → disponivel`
(True/False). Iniciar com pelo menos 4 livros cadastrados pelo programador.

### (Função específica) — Listar livros

Mostrar os livros em **ordem alfabética** (pode usar `sorted`), indicando se
cada um está “Disponível” ou “Emprestado”.

### (Função específica) — Emprestar livro

Pedir o título; se existir e estiver disponível, marcá-lo como emprestado. Se
não existir ou já estiver emprestado, informar. Usar funções de String para
comparar o título ignorando maiúsculas/minúsculas.

### (Função específica) — Devolver livro

Pedir o título e marcá-lo como disponível novamente, se existir e estiver
emprestado.

---

## Q3 (3,0 pontos) — Calculadora Modular (imports) + Testes

Crie os arquivos `operacoes.py` (funções), `main.py` (programa principal) e o
arquivo de testes.

### (Função específica) — arquivo `operacoes.py`

Implemente `somar(a, b)`, `subtrair(a, b)`, `multiplicar(a, b)` (todas com
retorno). A função `dividir(a, b)` deve lançar uma exceção caso `b` seja 0.
Implemente também `media(lista)`, que recebe uma lista de números e retorna a
média; se a lista estiver vazia, lançar uma exceção.

### (Função específica) — arquivo `main.py`

Importar as funções de `operacoes.py`. Criar um menu simples que peça dois
números e a operação desejada e mostre o resultado. Usar `try/except` para
tratar entradas não numéricas e divisão por zero.

### (Testes)

Criar `test_operacoes.py` com testes unitários (pytest **ou** unittest) para:
as quatro operações, divisão por zero (deve lançar exceção), média de uma lista
e média de uma lista vazia (deve lançar exceção).
