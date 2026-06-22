# LISTA 01

## ALGORITMOS E LÓGICA DE PROGRAMAÇÃO

**Prova Simulada — Revisão** | **Valor: 10,0 pontos** | **Dificuldade: 4/5**

---

### Instruções gerais

- O programa deve ser dividido em **funções específicas**; a função
  principal deve ser a `main()`, que orquestra o programa.
- Não utilizar classes nem conceitos de orientação a objetos.
- Utilizar `try/except` sempre que houver entrada de dados do usuário ou risco
  de erro.
- Onde indicado, criar **testes unitários** com pytest ou unittest.
- Cada questão integra vários conteúdos: listas, dicionários, strings, funções,
  imports, leitura de arquivos, try/except, ordenação e testes.

---

## Q1 (4,0 pontos) — Jogo de Quiz (Perguntas e Respostas)

Faça um programa de um jogo de quiz, no qual o usuário responde perguntas e
recebe uma pontuação ao final. O programa deve ser separado em funções
específicas, sendo a principal a função `main()`, que controla todo o fluxo do
jogo.

### (Função específica) — Carregar perguntas

Crie uma função que leia as perguntas de um arquivo `perguntas.txt`. Cada linha
do arquivo segue o formato `pergunta;resposta` (ex.: _Capital de
Alagoas;Maceió_). A função deve retornar uma estrutura de dados (lista de
dicionários ou lista de listas) com as perguntas e respostas. Caso o arquivo não
exista, deve tratar a exceção `FileNotFoundError` e encerrar o jogo com uma
mensagem amigável.

### (Função específica) — Escolha do modo

Solicite ao usuário escolher entre: **1)** responder as perguntas em ordem
aleatória (usar o módulo `random`); **2)** responder na ordem do arquivo. Se
digitar um valor diferente de 1 e 2, encerrar o programa. Se for digitado algo
que não seja número, a exceção deve ser tratada para não quebrar o jogo.

### (Função específica) — Aplicar uma pergunta

Crie uma função que receba uma pergunta, mostre o enunciado, leia a resposta do
usuário e retorne se ele acertou. A comparação deve ignorar
maiúsculas/minúsculas e espaços nas pontas (usar funções de String como
`.lower()` e `.strip()`).

### (Função específica) — Pontuação

A cada acerto, somar 1 ponto. Ao final, mostrar quantas perguntas o usuário
acertou do total e a porcentagem de acerto (ex.: _Você acertou 7 de 10 (70%)_).

### (Função específica) — Salvar resultado

Ao final do jogo, gravar no arquivo `resultados.txt` (modo de acréscimo) uma
linha com a pontuação obtida, para manter um histórico de partidas.

---

## Q2 (3,0 pontos) — Gerenciamento de Estoque com Menu e Ordenação

Faça um programa para gerenciar um pequeno estoque. Deve haver um menu (função
específica) com as opções:

1. Listar produtos,
2. Cadastrar produto,
3. Remover produto,
4. Sair.

O menu deve se repetir até o usuário
escolher Sair e chamar a função apropriada para cada opção.

### (Função específica) — Cadastrar produto

Solicitar nome, preço e quantidade. Armazenar em um dicionário no formato
`nome → {"preco": valor, "quantidade": valor}`. Validar: o preço deve ser maior
que 0 e a quantidade maior ou igual a 0; caso contrário, lançar uma exceção que
deve ser tratada, sem encerrar o programa. Se o produto já existir, informar.

### (Função específica) — Listar produtos

Listar os produtos em **ordem crescente de preço** (pode usar funções de
ordenação de lista, como `sorted` com `key`). Mostrar nome, preço e quantidade
de cada um. Se não houver produtos cadastrados, informar.

### (Função específica) — Remover produto

Solicitar o nome do produto e removê-lo do dicionário, se existir. Caso
contrário, informar que ele não está cadastrado.

---

## Q3 (3,0 pontos) — Analisador de Texto + Testes Unitários

Crie um arquivo `texto_utils.py` com as funções abaixo e um arquivo de testes
que as importe.

### (Função específica) — `contar_palavras(frase)`

Recebe uma frase e retorna um **dicionário** com a quantidade de vezes que cada
palavra aparece, ignorando maiúsculas/minúsculas. Ex.: _“O rato roeu o rato”_ →
`{"o": 2, "rato": 2, "roeu": 1}`.

### (Função específica) — `palavra_mais_frequente(frase)`

Deve **reutilizar** a função `contar_palavras` e retornar a palavra que mais
aparece na frase.

### (Função específica) — `eh_palindromo(palavra)`

Retorna `True` se a palavra for um palíndromo (lê-se igual nos dois sentidos),
ignorando maiúsculas/minúsculas. Ex.: _“Arara”_ → `True`.

### (Testes)

Crie `test_texto_utils.py` com testes unitários (pytest **ou** unittest)
cobrindo: contagem correta de palavras, palavra mais frequente, um palíndromo
verdadeiro e um falso.
