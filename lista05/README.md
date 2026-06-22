# LISTA 05

## ALGORITMOS E LÓGICA DE PROGRAMAÇÃO

**Prova Simulada — Revisão** | **Valor: 10,0 pontos** | **Dificuldade: 5/5**

---

### Instruções gerais

- O programa deve ser dividido em **funções específicas**; a função principal
  deve ser a `main()`, que orquestra o programa.
- Não utilizar classes nem conceitos de orientação a objetos.
- Utilizar `try/except` sempre que houver entrada de dados ou risco de erro.
- Onde indicado, criar **testes unitários** com pytest ou unittest.
- Atenção aos **casos extremos** (arquivo vazio, linhas mal formatadas, faixas
  de valores, divisão por zero, lista vazia). Eles valem pontos.

---

## Q1 (5,0 pontos) — Folha de Pagamento com Faixas de Desconto

O setor de RH de uma empresa precisa automatizar o cálculo da **folha de
pagamento**. Os dados dos funcionários estão no arquivo `funcionarios.txt`, com
uma pessoa por linha no formato:

```txt
nome;cargo;salario_base;horas_extras
```

Exemplo:

```txt
Ana Souza;Analista;3500.00;10
Bruno Lima;Gerente;8000.00;0
Carla Dias;Estagiario;1500.00;5
```

Regras de cálculo do salário de cada funcionário:

1. **Hora extra:** o valor da hora normal é `salario_base / 220`. A hora extra
   vale **1,5×** a hora normal. Total de horas extras =
   `(salario_base / 220) * 1.5 * horas_extras`.
2. **Salário bruto** = `salario_base + total_horas_extras`.
3. **Desconto de INSS** (aplicado sobre o salário bruto), por **faixas
   progressivas** — atenção, é progressivo, igual ao imposto de renda:
   - até **R$ 1.500,00** → 7,5%
   - da parte entre **R$ 1.500,01 e R$ 3.000,00** → 9%
   - da parte entre **R$ 3.000,01 e R$ 6.000,00** → 12%
   - da parte **acima de R$ 6.000,00** → 14%
   - _(Ex.: para um bruto de R$ 4.000, o desconto é 7,5% sobre 1500 + 9%
     sobre 1500 + 12% sobre 1000.)_
4. **Salário líquido** = salário bruto − desconto de INSS.

### (Função específica) — Ler funcionários

- Ler o arquivo `funcionarios.txt` e retornar uma lista de dicionários. Linhas
  mal formatadas (campos faltando, salário ou horas que não são números) devem ser
  **ignoradas** com `try/except`. Tratar também `FileNotFoundError`.

### (Função específica) — Calcular INSS

- Função que recebe o salário bruto e retorna o valor do desconto de INSS
  calculado **por faixas progressivas** (conforme a tabela acima). Esta função
  deve ser independente, pois será testada isoladamente.

### (Função específica) — Calcular salário

- Função que recebe um funcionário (salário base e horas extras) e retorna um
  dicionário com `bruto`, `inss` e `liquido`, reutilizando a função de INSS.

### (Função específica) — Relatório

- Gerar um relatório, **ordenado do maior para o menor salário líquido**,
  mostrando nome, cargo, bruto, INSS e líquido de cada funcionário, em colunas
  alinhadas. (Pode usar `sorted` com `key`.)

### (Função específica) — Estatísticas por cargo

- Usando um **dicionário**, calcular e mostrar, **para cada cargo**, a quantidade
  de funcionários e a média de salário líquido daquele cargo. Mostrar também o
  funcionário com o **maior** líquido geral.

### (Função específica) — Salvar relatório

- Gravar o relatório completo em um arquivo `folha_calculada.txt`.

### (Testes — Q1: Folha de Pagamento)

- Criar `test_folha.py` com testes unitários (pytest **ou** unittest) para a
  **função de INSS**, cobrindo um valor em cada faixa (ex.: 1000, 2000, 4000
  e 8000) e validando os totais progressivos esperados.

---

## Q2 (5,0 pontos) — Análise de Log de Acessos

Você administra um pequeno site e quer entender o comportamento dos visitantes a
partir do **log de acessos** do servidor. O arquivo `acessos.txt` registra uma
requisição por linha, no formato:

```txt
data_hora;usuario;url;status
```

Exemplo:

```txt
2024-05-01 10:23;ana;/home;200
2024-05-01 10:24;bruno;/produtos;200
2024-05-01 10:25;ana;/login;404
2024-05-01 11:02;carla;/home;500
```

O campo `status` é o código HTTP: valores **maiores ou iguais a 400** indicam
**erro**. O campo `data_hora` está no formato `AAAA-MM-DD HH:MM` — a **hora**
são os dois dígitos após o espaço.

### (Função específica) — Ler o log

Ler o arquivo `acessos.txt` e retornar uma lista de dicionários
`{"data_hora":..., "usuario":..., "url":..., "status":...}` (status
convertido para inteiro). Linhas mal formatadas devem ser **ignoradas** com
`try/except`. Tratar `FileNotFoundError`.

### (Função específica) — URLs mais acessadas

Receber a lista de acessos e um número `n`, e retornar as **`n` URLs mais
acessadas**, da mais para a menos acessada. Use um **dicionário** para contar e
ordene o resultado (em empate, desempate por ordem alfabética da URL).

### (Função específica) — Usuários mais ativos

Retornar, em ordem decrescente de número de acessos, quantos acessos cada
usuário fez.

### (Função específica) — Relatório de erros

Contar quantos acessos resultaram em erro (status ≥ 400) e mostrar **quais
URLs** geraram erro e quantas vezes cada uma.

### (Função específica) — Acessos por hora

Usando o trecho da hora dentro de `data_hora` (manipulação de String), montar
um **dicionário** `hora → quantidade de acessos` e mostrar em ordem crescente
de hora. Identificar a **hora de pico** (a com mais acessos).

### (Função específica) — Buscar por usuário

Receber o nome de um usuário e listar todos os acessos dele (data/hora, URL e
status). Se o usuário não tiver nenhum acesso, informar.

### (Função específica) — Menu

Criar um menu (`main()`) que permita escolher qual relatório gerar, repetindo
até o usuário escolher sair.

### (Testes — Q2: Análise de Log)

Criar `test_log.py` com testes unitários (pytest **ou** unittest), a partir de
uma lista fixa de acessos, para: a contagem de URLs mais acessadas, a contagem
de erros e o agrupamento de acessos por hora.
