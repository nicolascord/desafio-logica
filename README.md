# 🦸 Classificador de Nível de Herói

Projeto desenvolvido como desafio de fixação de **Lógica de Programação**
(trilha DIO), aplicando os conceitos de:

- ✅ Variáveis
- ✅ Operadores (aritméticos, relacionais e lógicos)
- ✅ Estruturas de decisão (`if` / `elif` / `else`)
- ✅ Laços de repetição (`while` / `for`)

## 📋 Descrição do desafio

Criar um programa que armazene o **nome** e a **quantidade de XP**
(experiência) de um herói e, a partir de uma estrutura de decisão,
classifique o herói em um dos níveis abaixo:

| Faixa de XP           | Nível       |
|------------------------|-------------|
| até 1.000               | Ferro       |
| 1.001 a 2.000            | Bronze      |
| 2.001 a 5.000            | Prata       |
| 5.001 a 7.000            | Ouro        |
| 7.001 a 8.000            | Platina     |
| 8.001 a 9.000            | Ascendente  |
| 9.001 a 10.000           | Imortal     |
| acima de 10.001          | Radiante    |

Ao final, o programa exibe:

```
O Herói de nome {nome} está no nível de {nivel}
```

## 🚀 Melhorias implementadas em relação ao desafio original

Além do que foi pedido, este projeto também traz:

- **Menu interativo** com laço de repetição, permitindo classificar
  vários heróis sem precisar reiniciar o programa;
- **Validação de entrada**: o programa não aceita XP negativo ou texto
  no lugar de número, pedindo novamente até receber um valor válido;
- **Histórico da sessão**: lista todos os heróis já classificados
  durante a execução;
- **Testes automatizados** (`unittest`) cobrindo todas as faixas de
  classificação, incluindo os valores-limite de cada faixa.

## 🗂️ Estrutura do repositório

```
heroi-classificador/
├── classificador_heroi.py       # Programa principal
├── test_classificador_heroi.py  # Testes automatizados
├── README.md                    # Este arquivo
└── LICENSE                      # Licença MIT
```

## ▶️ Como executar

Pré-requisito: ter o **Python 3** instalado.

```bash
# Clone o repositório
git clone https://github.com/SEU-USUARIO/heroi-classificador.git
cd heroi-classificador

# Execute o programa
python3 classificador_heroi.py
```

## 🧪 Como rodar os testes

```bash
python3 -m unittest test_classificador_heroi.py -v
```

## 💻 Exemplo de execução

```
==================================================
   CLASSIFICADOR DE NÍVEL DE HERÓI
==================================================
Selecione uma opção:
1 - Classificar um novo herói
2 - Ver histórico de heróis classificados
3 - Sair
Opção: 1
Digite o nome do herói: Astrix
Digite a quantidade de XP do herói: 6500

O Herói de nome Astrix está no nível de Ouro
```

## 🛠️ Tecnologias utilizadas

- Python 3 (biblioteca padrão, sem dependências externas)

## 📚 Sobre o projeto

Projeto criado para prática e apresentação em portfólio, a partir do
desafio "Classificador de Nível de Herói" proposto na trilha de
Lógica de Programação da [DIO](https://www.dio.me/).

## 📄 Licença

Este projeto está sob a licença MIT — veja o arquivo [LICENSE](LICENSE)
para mais detalhes.
