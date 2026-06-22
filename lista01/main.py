def cria_banco_questoes(txt: str):
    with open(txt, "r", encoding="UTF-8") as arquivo:
        linhas = arquivo.read()

    linhas = linhas.strip()
    linhas = linhas.split("\n")
    questoes = list()
    for i in range(0, len(linhas), 2):
        pergunta = linhas[i]
        alternativas = linhas[i + 1].split(" | ")
        alt_correta = alternativas.pop(
            0
        )  # Tirando a alternativa correta da lista e salvando ela.
        questoes.append(
            {
                "pergunta": pergunta,
                "alternativas": alternativas,
                "alt_correta": alt_correta,
            }
        )

    return questoes


for i in cria_banco_questoes("perguntas.txt"):
    print(i)
