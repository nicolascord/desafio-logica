"""
Classificador de Nível de Herói
================================

Desafio de projeto (DIO) - Lógica de Programação

Conceitos aplicados:
    - Variáveis
    - Operadores (aritméticos, relacionais e lógicos)
    - Estruturas de decisão (if / elif / else)
    - Laços de repetição (while / for)

Regras de classificação por XP (experiência):
    XP < 1.000                -> Ferro
    1.001 <= XP <= 2.000       -> Bronze
    2.001 <= XP <= 5.000       -> Prata
    5.001 <= XP <= 7.000       -> Ouro
    7.001 <= XP <= 8.000       -> Platina
    8.001 <= XP <= 9.000       -> Ascendente
    9.001 <= XP <= 10.000      -> Imortal
    XP >= 10.001               -> Radiante

Autor: (Nicolas Cordeiro Rodrigues)
"""

from typing import List, Tuple

# Lista (banco de dados em memória) para guardar os heróis já classificados
# durante a execução do programa.
heroi_banco_dados: List[Tuple[str, int, str]] = []


def classificar_nivel(xp: int) -> str:
    """
    Recebe a quantidade de XP de um herói e devolve o nível correspondente.

    Utiliza uma estrutura de decisão (if / elif / else) e operadores
    relacionais para comparar a faixa de experiência.
    """
    if xp < 1000:
        nivel = "Ferro"
    elif xp <= 2000:
        nivel = "Bronze"
    elif xp <= 5000:
        nivel = "Prata"
    elif xp <= 7000:
        nivel = "Ouro"
    elif xp <= 8000:
        nivel = "Platina"
    elif xp <= 9000:
        nivel = "Ascendente"
    elif xp <= 10000:
        nivel = "Imortal"
    else:
        nivel = "Radiante"

    return nivel


def ler_xp() -> int:
    """
    Faz a leitura do XP digitado pelo usuário, validando a entrada
    com um laço de repetição (while) até que um número inteiro
    não-negativo seja informado.
    """
    while True:
        entrada = input("Digite a quantidade de XP do herói: ").strip()
        try:
            xp = int(entrada)
        except ValueError:
            print(">> Valor inválido. Digite apenas números inteiros.\n")
            continue

        if xp < 0:
            print(">> O XP não pode ser negativo. Tente novamente.\n")
            continue

        return xp


def exibir_resultado(nome: str, nivel: str) -> None:
    """Exibe a mensagem final formatada conforme pedido no desafio."""
    print(f"\nO Herói de nome {nome} está no nível de {nivel}\n")


def exibir_tabela_niveis() -> None:
    """Mostra a tabela de referência de níveis (apenas informativo)."""
    tabela = [
        ("Ferro", "até 1.000"),
        ("Bronze", "1.001 a 2.000"),
        ("Prata", "2.001 a 5.000"),
        ("Ouro", "5.001 a 7.000"),
        ("Platina", "7.001 a 8.000"),
        ("Ascendente", "8.001 a 9.000"),
        ("Imortal", "9.001 a 10.000"),
        ("Radiante", "acima de 10.001"),
    ]
    print("Tabela de níveis:")
    for nivel, faixa in tabela:
        print(f"  - {nivel:<11} -> XP {faixa}")
    print()


def exibir_historico() -> None:
    """Exibe todos os heróis já classificados na sessão atual (laço for)."""
    if not heroi_banco_dados:
        print("Nenhum herói classificado ainda nesta sessão.\n")
        return

    print("\nHistórico de heróis classificados nesta sessão:")
    for indice, (nome, xp, nivel) in enumerate(heroi_banco_dados, start=1):
        print(f"  {indice}. {nome} - XP: {xp} - Nível: {nivel}")
    print()


def menu() -> None:
    """Loop principal do programa (laço de repetição)."""
    print("=" * 50)
    print("   CLASSIFICADOR DE NÍVEL DE HERÓI")
    print("=" * 50)
    exibir_tabela_niveis()

    while True:
        print("Selecione uma opção:")
        print("1 - Classificar um novo herói")
        print("2 - Ver histórico de heróis classificados")
        print("3 - Sair")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            nome = input("Digite o nome do herói: ").strip()
            while nome == "":
                nome = input("O nome não pode ser vazio. Digite o nome do herói: ").strip()

            xp = ler_xp()
            nivel = classificar_nivel(xp)

            heroi_banco_dados.append((nome, xp, nivel))
            exibir_resultado(nome, nivel)

        elif opcao == "2":
            exibir_historico()

        elif opcao == "3":
            print("Encerrando o programa. Até a próxima, herói!")
            break

        else:
            print(">> Opção inválida, tente novamente.\n")


if __name__ == "__main__":
    menu()
