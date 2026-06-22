# LISTA 04

## ALGORITMOS E LÓGICA DE PROGRAMAÇÃO

**Prova Simulada — Revisão** | **Valor: 10,0 pontos** | **Dificuldade: 5/5**

---

### Instruções gerais

- O programa deve ser dividido em **funções específicas**; a função principal
  deve ser a `main()`, que orquestra o programa.
- Não utilizar classes nem conceitos de orientação a objetos.
- Utilizar `try/except` sempre que houver entrada de dados ou risco de erro.
- Onde indicado, criar **testes unitários** com pytest ou unittest.
- Atenção aos **casos extremos** (arquivo vazio, linhas mal formatadas, empates,
  divisão por zero, lista vazia). Eles valem pontos.

---

## Q1 (5,0 pontos) — Tabela de Classificação de um Campeonato

Você foi contratado para construir o sistema que gera a **tabela de
classificação** de um campeonato de futebol. Os resultados de todas as partidas
já jogadas estão salvos em um arquivo de texto chamado `partidas.txt`. Cada
linha representa **uma partida** no formato:

```txt
TimeMandante;golsMandante;golsVisitante;TimeVisitante
```

Exemplo do conteúdo do arquivo:

```txt
Flamengo;2;1;Vasco
Palmeiras;0;0;Corinthians
Vasco;3;1;Palmeiras
Corinthians;1;2;Flamengo
```

Regras de pontuação: **vitória = 3 pontos**, **empate = 1 ponto**, **derrota = 0
pontos**.

### (Função específica) — Ler partidas

Ler o arquivo `partidas.txt` e retornar uma lista com as partidas válidas.
Linhas mal formatadas (número de campos errado, ou gols que não são números
inteiros) devem ser **ignoradas** usando `try/except`, sem quebrar o programa.
Se o arquivo não existir, tratar `FileNotFoundError` e encerrar com mensagem
amigável.

### (Função específica) — Montar a classificação

A partir das partidas, construir uma estrutura de dados (sugestão: **dicionário
de dicionários**) em que cada time tem: `pontos`, `vitorias`, `empates`,
`derrotas`, `gols_pro`, `gols_contra` e `saldo` (gols_pro − gols_contra). Um
time só deve aparecer na tabela se tiver jogado ao menos uma partida.

### (Função específica) — Ordenar a tabela (com desempate)

Ordenar os times aplicando, **nesta ordem**, os critérios de desempate:

1. maior número de **pontos**;
2. maior **saldo de gols**;
3. maior número de **gols pró**;
4. **ordem alfabética** do nome (último desempate).

A ordenação deve ser feita **manualmente** (Bubble Sort ou Selection Sort),
comparando os múltiplos critérios — **não** use `sort()` nem `sorted()`.

### (Função específica) — Exibir a tabela

Imprimir a classificação final numerada (1º, 2º, …), mostrando, para cada time,
nome, pontos, vitórias, empates, derrotas e saldo, alinhados em colunas.

### (Função específica) — Consultar um time

Receber o nome de um time (ignorando maiúsculas/minúsculas) e mostrar todas as
suas estatísticas. Se o time não existir na tabela, informar.

### (Testes — Q1: Classificação)

Criar `test_campeonato.py` com testes unitários (pytest **ou** unittest) para a
função que monta a classificação, verificando, a partir de uma lista fixa de
partidas: pontos atribuídos corretamente, saldo de gols correto e a contagem de
vitórias/empates/derrotas.

---

## Q2 (5,0 pontos) — Mensagens Secretas: Cifra de César e Análise de Frequência

Um grupo de estudantes troca **mensagens secretas** usando a _Cifra de César_:
cada letra do texto é deslocada um número fixo de posições no alfabeto. Por
exemplo, com chave **3**, a letra `A` vira `D`, `B` vira `E`, e assim por
diante (após `Z`, volta ao começo: `X` → `A`). Você deve construir as
ferramentas para **cifrar**, **decifrar** e até **tentar quebrar** uma mensagem
interceptada.

Considere apenas as letras de **A a Z** (sem acentos). Caracteres que não forem
letras (espaços, números, pontuação) permanecem **inalterados**, e
maiúsculas/minúsculas devem ser preservadas.

### (Função específica) — `cifrar(texto, chave)`

Recebe um texto e uma chave (inteiro) e retorna o texto cifrado, deslocando cada
letra `chave` posições à frente, com “volta” ao início do alfabeto quando
passar de `Z`. (Dica: use `ord()` e `chr()`, ou um alfabeto em string com a
operação de resto `%`.)

### (Função específica) — `decifrar(texto, chave)`

Recebe um texto cifrado e a chave, e retorna o texto original (deslocamento no
sentido contrário). Deve valer a propriedade: `decifrar(cifrar(t, k), k) == t`.

### (Função específica) — `frequencia_letras(texto)`

Retorna um **dicionário** com a quantidade de vezes que cada letra (de A a Z,
sem distinção de maiúscula/minúscula) aparece no texto, ignorando os demais
caracteres.

### (Função específica) — `quebrar_cifra(texto)`

Tenta descobrir a chave de uma mensagem interceptada **sem conhecê-la**.
Estratégia: a letra mais frequente do português costuma ser o `a` ou o `e`.
Calcule a letra mais frequente do texto cifrado, assuma que ela corresponde a
`a`, deduza a chave provável e retorne o texto decifrado com essa chave (além
da chave encontrada).

### (Função específica) — Processar arquivo

Ler o arquivo `mensagens.txt` (uma mensagem por linha), cifrar todas com uma
chave informada pelo usuário e gravar o resultado em `cifradas.txt`. Tratar
com `try/except` o caso de o arquivo não existir e o caso de a chave digitada
não ser um número inteiro.

### (Função específica) — Menu

Criar um menu (função `main()`) com as opções: 1) Cifrar um texto, 2) Decifrar
um texto, 3) Quebrar uma mensagem, 4) Processar o arquivo de mensagens, 5) Sair.

### (Testes — Q2: Cifra de César)

Criar `test_cifra.py` com testes unitários (pytest **ou** unittest)
verificando: que `cifrar` produz o resultado esperado para uma entrada
conhecida, que `decifrar(cifrar(t, k), k)` devolve o texto original, e que
`frequencia_letras` conta corretamente.
