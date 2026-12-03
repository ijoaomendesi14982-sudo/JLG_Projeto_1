Jogo Bagels

1. Descrição do Projeto

O Bagels é um jogo desenvolvido em Python no âmbito de um trabalho de programação.

O objetivo do jogo é descobrir um número secreto de três algarismos diferentes, gerado aleatoriamente pelo computador.

O jogador dispõe de um máximo de 10 tentativas para descobrir o número. Após cada tentativa, o programa apresenta pistas que ajudam a encontrar a solução.

2. Regras do Jogo

O computador gera um número secreto com três algarismos diferentes.

O jogador deve introduzir uma tentativa com três algarismos, sem repetições.

Existem três tipos de pistas:

Fermi: um algarismo está correto e encontra-se na posição certa.

Pico: um algarismo está correto, mas encontra-se na posição errada.

Bagels: nenhum dos algarismos introduzidos pertence ao número secreto.

Se o jogador descobrir o número secreto, ganha o jogo. Caso contrário, perde quando esgotar as 10 tentativas.

3. Estrutura do Projeto

O projeto está organizado nos seguintes ficheiros:

JLG_Projeto_1/
│
├── config.py
├── segredo.py
├── pistas.py
├── testes.py
├── bagels.py
└── README.md

Função de cada ficheiro

Ficheiro

Responsabilidade

config.py

Guarda as configurações do jogo.

segredo.py

Gera o número secreto e valida as tentativas.

pistas.py

Compara a tentativa com o segredo e calcula as pistas.

testes.py

Verifica o funcionamento da função das pistas.

bagels.py

Contém o programa principal e gere o jogo.

4. Requisitos

Para executar o projeto, é necessário ter:

Python instalado no computador.

Um terminal ou editor de código, como o Visual Studio Code.

O projeto utiliza apenas módulos da biblioteca padrão do Python, não sendo necessária a instalação de bibliotecas externas.

5. Como Executar o Projeto

Passo 1 — Abrir a pasta do projeto

Abre a pasta do projeto no Visual Studio Code.

Passo 2 — Abrir o terminal

No Visual Studio Code, seleciona:

Terminal → Novo Terminal

Passo 3 — Executar o jogo

Escreve o seguinte comando:

py bagels.py

O jogo será iniciado no terminal.

6. Como Executar os Testes

Para verificar se a função responsável pelas pistas está a funcionar corretamente, executa:

py testes.py

Se todos os testes forem executados com sucesso, será apresentada a mensagem:

Todos os testes passaram!

7. Tecnologias Utilizadas

Python: linguagem de programação utilizada no desenvolvimento do jogo.

Git: sistema de controlo de versões.

GitHub: plataforma utilizada para alojar o repositório e colaborar no projeto.

8. Objetivos de Aprendizagem

Com este projeto pretende-se desenvolver conhecimentos e competências em:

Programação em Python.

Utilização de funções e módulos.

Condições e ciclos.

Manipulação de strings.

Geração de números aleatórios.

Validação de dados.

Criação e execução de testes.

Controlo de versões com Git.

Colaboração e gestão de branches através do GitHub.

9. Autores

Projeto desenvolvido em grupo no âmbito da unidade curricular de programação.

João

Gonçalo

Laila