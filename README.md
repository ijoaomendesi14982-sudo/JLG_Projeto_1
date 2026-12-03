# Jogo Bagels

## Descrição

Este projeto consiste no desenvolvimento do jogo **Bagels**, em Python, no âmbito de um trabalho de grupo.

O objetivo do jogo é descobrir um número secreto de três algarismos diferentes, gerado aleatoriamente pelo computador. O jogador dispõe de um máximo de dez tentativas para descobrir o número.

Depois de cada tentativa, o programa apresenta pistas que ajudam o jogador:

- **Fermi** — um algarismo está correto e encontra-se na posição certa.
- **Pico** — um algarismo está correto, mas encontra-se numa posição diferente.
- **Bagels** — nenhum dos algarismos introduzidos pertence ao número secreto.

Quando o jogador descobre o número, o programa informa que acertou. Se esgotar as tentativas, revela o número secreto.

## Regras

1. O número secreto tem três algarismos.
2. Os algarismos do número secreto são todos diferentes.
3. O jogador tem até dez tentativas.
4. As pistas são apresentadas por ordem alfabética.
5. O jogo valida as tentativas introduzidas pelo jogador.
6. No final de uma partida, o jogador pode escolher se pretende jogar novamente.

## Estrutura do projeto

O projeto está organizado nos seguintes ficheiros:

| Ficheiro | Responsabilidade |
|---|---|
| `config.py` | Define as constantes do jogo, como o número de algarismos e o limite de tentativas. |
| `segredo.py` | Gera o número secreto e valida as tentativas do jogador. |
| `pistas.py` | Compara a tentativa com o número secreto e devolve as pistas Fermi, Pico ou Bagels. |
| `testes.py` | Executa testes para verificar o funcionamento das funções do projeto. |
| `bagels.py` | Contém a execução principal e a interação com o jogador. |

## Requisitos

- Python 3 instalado.
- Terminal ou editor de código, como o Visual Studio Code.

O projeto utiliza módulos da biblioteca padrão do Python, não sendo necessária a instalação de bibliotecas externas.

## Como executar

1. Abrir a pasta do projeto no terminal.
2. Executar o jogo com:

   ```bash
   python bagels.py
   ```

   Em Windows, também pode ser possível utilizar:

   ```powershell
   py bagels.py
   ```

## Como executar os testes

Para executar os testes definidos no projeto:

```bash
python testes.py
```

Em Windows, também pode utilizar:

```powershell
py testes.py
```

Se todos os testes passarem, o programa deverá apresentar a mensagem de confirmação definida no ficheiro `testes.py`.

## Tecnologias e ferramentas

- **Python** — desenvolvimento do jogo.
- **Visual Studio Code** — edição e execução do código.
- **Git** — controlo de versões.
- **GitHub** — alojamento do repositório e colaboração entre os elementos do grupo.

## Objetivos de aprendizagem

Com este projeto pretende-se praticar:

- utilização de variáveis, condições e ciclos;
- criação e utilização de funções;
- utilização de módulos e importação de código;
- manipulação de strings e listas;
- geração de valores aleatórios;
- validação de dados introduzidos pelo utilizador;
- criação de testes com `assert`;
- utilização de Git e GitHub no desenvolvimento em grupo.

## Autores

Trabalho desenvolvido em grupo por:

- João
- Gonçalo
- Laila
