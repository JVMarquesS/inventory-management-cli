# 📦 Sistema de Gestão de Estoque (CLI)

Um sistema interativo de linha de comando (CLI) desenvolvido em Python para o gerenciamento básico de estoque de produtos, criado como projeto prático para consolidar conhecimentos em lógica de programação e estruturação de dados.

## 🚀 Sobre o Projeto

Este projeto simula o sistema interno de uma empresa fictícia (DataCode Solutions), permitindo que o usuário interaja com um menu no terminal para realizar operações de leitura e atualização de dados. O sistema foi desenvolvido com foco em criar um código limpo, blindado contra erros de digitação do usuário e seguindo as boas práticas da PEP 8.

## ⚙️ Funcionalidades

- **Visualização de Estoque:** Leitura iterativa da base de dados exibindo os produtos, quantidades atualizadas e preços formatados.
- **Entrada de Produtos (Abastecimento):** Adição de novas unidades a produtos já existentes, utilizando atribuição acumulativa.
- **Saída de Produtos (Venda):** Baixa no estoque com validação rigorosa de regra de negócio (impede que o saldo do estoque fique negativo).
- **Tratamento de Exceções (Fallback):** O sistema não "quebra" se o usuário digitar uma opção inválida no menu, retornando uma mensagem de erro amigável.
- **Encerramento Seguro:** Quebra controlada do laço de repetição infinito.

## 🛠️ Tecnologias e Conceitos Aplicados

- **Python 3**
- Estruturas de Dados Complexas (`Dicionários aninhados`)
- Estruturas de Repetição (`while True`, `for loops`)
- Estruturas Condicionais (`if`, `elif`, `else`)
- Manipulação e Formatação de Strings (`f-strings`, `.strip()`)
- Casting de Tipos (`int()`)

## 💻 Como executar o projeto

1. Certifique-se de ter o [Python](https://www.python.org/downloads/) instalado na sua máquina.
2. Clone este repositório:
   ```bash
   git clone [https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git](https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git)
