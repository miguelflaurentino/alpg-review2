# LISTA 02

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

## Q1 (4,0 pontos) — Gerenciador de Tarefas (To-Do) com Persistência em Arquivo

Faça um programa para gerenciar uma lista de tarefas. O programa deve ser
separado em funções específicas, sendo a principal a função `main()`, com um
menu:

1. Listar tarefas,
2. Adicionar tarefa
3. Concluir tarefa,
4. Remover tarefa,
5. Sair.

### (Função específica) — Carregar tarefas

Ao iniciar, ler o arquivo `tarefas.txt`, em que cada linha tem o formato
`descricao;prioridade;status` (status = `0` pendente ou `1` concluída),
carregando os dados em uma **lista de dicionários**. Se o arquivo não existir,
começar com a lista vazia (tratar `FileNotFoundError`).

### (Função específica) — Adicionar tarefa

Solicitar a descrição e a prioridade (1 = alta, 2 = média, 3 = baixa). Se a
prioridade não for 1, 2 ou 3, lançar uma exceção que deve ser tratada. A tarefa
nasce com status pendente.

### (Função específica) — Listar tarefas

Mostrar as tarefas **ordenadas por prioridade** (prioridade 1 primeiro). Indicar
visualmente as concluídas (ex.: `[X]`) e as pendentes (ex.: `[ ]`). Se não
houver tarefas, informar.

### (Função específica) — Concluir tarefa

Mostrar as tarefas numeradas, pedir o número da tarefa concluída e alterar o
status dela para concluída.

### (Função específica) — Salvar tarefas

Ao sair do programa, gravar todas as tarefas de volta no arquivo `tarefas.txt`,
no mesmo formato em que foram lidas, para que o estado seja mantido na próxima
execução.

---

## Q2 (3,0 pontos) — Validação de Cadastro (E-mail e Senha) + Testes

Crie um arquivo `validacao.py` com as funções de validação abaixo e um arquivo
de testes que as importe.

### (Função específica) — `validar_email(email)`

Retorna `True` se o e-mail for válido. Para ser válido, deve possuir: um nome
antes do `@`, o símbolo `@`, e um domínio com ao menos um **ponto** depois do
`@`. Caso contrário, retornar `False`.

### (Função específica) — `validar_senha(senha)`

Retorna `True` se a senha tiver no mínimo **6 caracteres**, contiver **letras e
números** e **ao menos uma letra maiúscula**. Caso contrário, `False`. (Dica:
percorra a string usando `.isupper()`, `.isdigit()` e `.isalpha()`.)

### (Função específica) — `cadastrar(email, senha)`

Deve **reutilizar** as duas funções acima. Se o e-mail ou a senha forem
inválidos, lançar uma **exceção** com uma mensagem explicando o motivo da
recusa.

### (Testes)

Crie `test_validacao.py` com testes unitários (pytest **ou** unittest) para:
e-mail válido e inválido, senha válida e inválida, e a exceção lançada ao tentar
cadastrar com dados inválidos.

---

## Q3 (3,0 pontos) — Boletim da Turma a partir de Arquivo (Ordenação Manual)

Faça um programa que leia o arquivo `notas.txt`, no qual cada linha tem o
formato `nome;nota`.

### (Função específica) — Ler notas

Ler o arquivo e retornar uma **lista de dicionários** no formato
`{"nome":..., "nota":...}`. Linhas mal formatadas (por exemplo, nota que não
é número) devem ser **ignoradas com `try/except`**, sem quebrar o programa.

### (Função específica) — Estatísticas

Calcular e mostrar: a média da turma, o aluno com a **maior** nota e o aluno com
a **menor** nota (nome + nota), e quantos alunos foram aprovados (nota ≥ 6) e
quantos reprovados.

### (Função específica) — Ranking

Mostrar os alunos ordenados da **maior para a menor** nota. A ordenação deve ser
feita **manualmente** (Bubble Sort ou Selection Sort), **sem** usar `sort()`
nem `sorted()`.
