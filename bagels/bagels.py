from config import MAX_TENTATIVAS
from segredo import gerar_segredo, tentativa_valida
from pistas import obter_pistas


def main():
    print("=" * 40)
    print("          JOGO BAGELS")
    print("=" * 40)

    print("Tenta descobrir o número secreto!")
    print()
    print("Pico: algarismo correto na posição errada.")
    print("Fermi: algarismo correto na posição certa.")
    print("Bagels: nenhum algarismo correto.")
    print()
    print(f"Tens {MAX_TENTATIVAS} tentativas.")
    print("=" * 40)

    segredo = gerar_segredo()

    for numero_tentativa in range(1, MAX_TENTATIVAS + 1):

        print(f"\nTentativa {numero_tentativa} de {MAX_TENTATIVAS}")

        tentativa = input("Introduz um número: ").strip()

        while not tentativa_valida(tentativa):
            print("Tentativa inválida!")
            print("Introduz três algarismos diferentes.")

            tentativa = input("Introduz um número: ").strip()

        pistas = obter_pistas(tentativa, segredo)

        if pistas == "Acertaste!":
            print("\nParabéns! Descobriste o número secreto!")
            return

        print("Pistas:", pistas)

    print("\nAcabaram as tentativas!")
    print("O número secreto era:", segredo)


if __name__ == "__main__":
    main()
