"""
Sistema de Gestão de Estoque - DataCode Solutions

Este script consiste em uma aplicação de console interativa para gerenciamento 
básico de estoque. Ele atende aos requisitos de visualização, registro de entradas 
(abastecimento) e saídas (vendas) com validação de saldo de negócio. 
Implementa tratamento de exceções (fallback) para inputs inválidos do usuário, 
seguindo as diretrizes de formatação PEP 8.
"""

# 1. Estruturação dos dados iniciais (Dicionário de Dicionários)
estoque_produtos = {
    "Notebook": {"quantidade": 5, "preco": 3499.90},
    "Mouse Wireless": {"quantidade": 15, "preco": 79.90},
    "Teclado Mecanico": {"quantidade": 10, "preco": 249.00}
}

# 2. Laço de repetição principal (Menu Interativo)
while True:
    # Exibição do menu de opções no terminal
    print("\n=== SISTEMA DE GESTÃO DE ESTOQUE ===")
    print("1 - Visualizar Estoque Atual")
    print("2 - Registrar Entrada de Produto")
    print("3 - Registrar Saída de Produto")
    print("4 - Sair do Sistema")
    
    # Captura da escolha do usuário (utilizando .strip() para limpar espaços em branco acidentais)
    opcao_selecionada = input("Digite o número da opção desejada: ").strip()

    # --- OPÇÃO 1: VISUALIZAÇÃO DO ESTOQUE ---
    if opcao_selecionada == "1":
        print("\n--- ESTOQUE ATUAL ---")
        for produto, info in estoque_produtos.items():
            print(f"Produto: {produto} | Quantidade: {info['quantidade']} | Preço: R$ {info['preco']:.2f}")

    # --- OPÇÃO 2: REGISTRO DE ENTRADA (ABASTECIMENTO) ---
    elif opcao_selecionada == "2":
        print("\n--- REGISTRAR ENTRADA DE PRODUTO ---")
        produto_entrada = input("Digite o nome do produto que deseja abastecer: ")
        
        # Validação: Verifica se o produto existe na base de dados
        if produto_entrada in estoque_produtos:
            # Casting de string para int na captura da quantidade
            nova_quantidade = int(input(f"Digite a quantidade para adicionar ao estoque de {produto_entrada}: "))
            
            # Atribuição acumulativa para atualizar o saldo
            estoque_produtos[produto_entrada]["quantidade"] += nova_quantidade
            print(f"Estoque atualizado! Novo saldo de {produto_entrada}: {estoque_produtos[produto_entrada]['quantidade']} unidades.")
        else:
            print("Operação falhou: Produto não encontrado no sistema.")

    # --- OPÇÃO 3: REGISTRO DE SAÍDA (VENDA) ---
    elif opcao_selecionada == "3":
        print("\n--- REGISTRAR SAÍDA DE PRODUTO ---")
        produto_saida = input("Digite o nome do produto que deseja vender: ")
        
        if produto_saida in estoque_produtos:
            quantidade_venda = int(input(f"Digite a quantidade para a venda de {produto_saida}: "))
            
            # Regra de negócio (Validação de saldo): Impede estoque negativo
            if estoque_produtos[produto_saida]["quantidade"] >= quantidade_venda:
                # Atribuição subtrativa para dar baixa no estoque
                estoque_produtos[produto_saida]["quantidade"] -= quantidade_venda
                print("Venda realizada com sucesso!")
            else:
                print("Operação cancelada: Estoque insuficiente.")
        else:
            print("Operação falhou: Produto não encontrado no sistema.")

    # --- OPÇÃO 4: ENCERRAMENTO SEGURO ---
    elif opcao_selecionada == "4":
        print("\nEncerrando o sistema da DataCode Solutions. Até logo!")
        # Quebra do laço infinito
        break

    # --- TRATAMENTO DE ERRO (FALLBACK) ---
    else:
        # Trata qualquer input que não seja "1", "2", "3" ou "4"
        print("\nErro: Opção inválida! Por favor, escolha um número de 1 a 4.")