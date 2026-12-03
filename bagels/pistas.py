def obter_pistas(tentativa, segredo):
    """
    Compara a tentativa com o segredo e devolve as pistas.

    Fermi: algarismo correto na posição certa.
    Pico: algarismo correto na posição errada.
    Bagels: nenhum algarismo correto.
    """

    if tentativa == segredo:
        return "Acertaste!"

    pistas = []

    for i in range(len(tentativa)):

        if tentativa[i] == segredo[i]:
            pistas.append("Fermi")

        elif tentativa[i] in segredo:
            pistas.append("Pico")

    if len(pistas) == 0:
        return "Bagels"

    pistas.sort()

    return " ".join(pistas)