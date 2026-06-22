# Lista de Revisão da Segunda Prova de Algoritmos e Lógica de Programação

Este repositório reúne as listas de exercícios de revisão para a segunda prova
da disciplina de Algoritmos e Lógica de Programação, abordando os principais
conteúdos cobrados na avaliação.

## Instruções Comuns

Todas as listas de exercícios devem seguir as seguintes diretrizes comuns:

- Dividir o programa em funções específicas, com a `main()` orquestrando
  o programa.
- Não utilizar classes ou conceitos de orientação a objetos (OO).
- Utilizar `try/except` sempre que houver entrada de dados do usuário ou risco
  de erro.
- Criar testes com pytest ou unittest onde indicado.

## Listas Disponíveis

| Lista                         | Tema                                     |
| ----------------------------- | ---------------------------------------- |
| [Lista 01](lista01/README.md) | Prova Simulada — Revisão                 |
| [Lista 02](lista02/README.md) | Prova Simulada — Revisão                 |
| [Lista 03](lista03/README.md) | Prova Simulada — Revisão                 |
| [Lista 04](lista04/README.md) | Tabela de Classificação / Cifra de César |
| [Lista 05](lista05/README.md) | Folha de Pagamento / Análise de Log      |

## 🚀 Pré-requisitos

Para rodar o projeto em outra máquina, certifique-se de ter instalado:

- [mise](https://mise.jdx.dev/) (gerenciador de versões)
- Python (gerenciado automaticamente pelo mise)

## 🔧 Configuração do Ambiente

Siga os passos abaixo no terminal para preparar a máquina e executar os testes
de qualquer uma das listas (substitua `lista0N` pelo nome da pasta da lista
desejada, como `lista01`):

### 1. Entrar na pasta da lista desejada

```bash
cd lista0N
```

### 2. Configurar a versão correta do Python

Como o projeto utiliza o `mise`, execute o comando abaixo para garantir que a
versão do Python especificada no arquivo `.mise.toml` esteja instalada e ativa
no diretório:

```bash
mise install
```

### 3. Criar e ativar o ambiente virtual

Crie um ambiente isolado para instalar as bibliotecas do projeto:

```bash
# Criar o ambiente virtual
python -m venv .venv

# Ativar o ambiente (Linux/macOS)
source .venv/bin/activate

# Ativar o ambiente (Windows - PowerShell)
# .venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

Com o ambiente virtual ativado, instale o `pytest` e a biblioteca `tabulate`:

```bash
pip install -r requirements.txt
```

## 🧪 Executando os Testes

Para rodar todas as questões e verificar as respostas, basta executar o
comando do Pytest na pasta da lista selecionada:

```bash
pytest
```

Se quiser ver uma saída mais detalhada com o nome de cada teste executado,
utilize:

```bash
pytest -v
```
