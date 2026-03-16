"""
Exemplos de uso dos dados de teste para detectar bugs específicos

Este arquivo demonstra como usar o módulo dados_teste.py para criar
testes que detectem cada um dos 6 bugs propositais da classe CarrinhoDeCompras.

IMPORTANTE: Este arquivo é apenas para demonstração educacional.
Os testes reais devem ser implementados em arquivos de teste separados.
"""

import sys
import os
from pathlib import Path

# Adicionar o diretório raiz do projeto ao path
projeto_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(projeto_root))

import pytest
from src.carrinho_compras.carrinho import CarrinhoDeCompras
from tests.test_carrinho_compras.dados_teste import (
    obter_dados_bug_1,
    obter_dados_bug_2, 
    obter_dados_bug_3,
    obter_dados_bug_4,
    obter_dados_bug_5,
    obter_dados_bug_6,
    calcular_total_esperado,
    calcular_desconto_esperado,
    gerar_produto_valido,
    gerar_cupom_invalido,
    PRODUTOS_VALIDOS,
    CUPONS_VALIDOS
)


# ============================================================================
# EXEMPLOS PARA DETECTAR BUG 1: Quantidade negativa não validada
# ============================================================================

def exemplo_detectar_bug_1():
    """
    Exemplo de como detectar Bug 1: adicionar_produto() não valida quantidade negativa
    
    ESTE TESTE DEVE FALHAR porque o bug permite quantidade negativa
    """
    carrinho = CarrinhoDeCompras()
    
    # Usar dados específicos para Bug 1
    produtos_invalidos = obter_dados_bug_1()
    
    for nome, preco, quantidade in produtos_invalidos:
        print(f"Testando produto: {nome}, preço: {preco}, quantidade: {quantidade}")
        
        # Este teste deveria passar (gerar exceção), mas falhará devido ao bug
        try:
            with pytest.raises(ValueError, match="quantidade.*negativa"):
                carrinho.adicionar_produto(nome, preco, quantidade)
            print("✅ Validação funcionou corretamente")
        except AssertionError:
            print("❌ BUG DETECTADO: Quantidade negativa foi aceita!")


# ============================================================================
# EXEMPLOS PARA DETECTAR BUG 2: remover_produto() sempre retorna True
# ============================================================================

def exemplo_detectar_bug_2():
    """
    Exemplo de como detectar Bug 2: remover_produto() sempre retorna True
    
    ESTE TESTE DEVE FALHAR porque o bug sempre retorna True
    """
    carrinho = CarrinhoDeCompras()
    
    # Adicionar um produto válido
    carrinho.adicionar_produto("Produto_Existente", 100.0, 1)
    
    # Usar dados específicos para Bug 2
    produtos_inexistentes = obter_dados_bug_2()
    
    for nome_inexistente in produtos_inexistentes:
        print(f"Tentando remover produto inexistente: {nome_inexistente}")
        
        resultado = carrinho.remover_produto(nome_inexistente)
        
        if resultado is True:
            print("❌ BUG DETECTADO: remover_produto() retornou True para produto inexistente!")
        else:
            print("✅ Comportamento correto: retornou False")


# ============================================================================
# EXEMPLOS PARA DETECTAR BUG 3: calcular_total() não considera quantidade
# ============================================================================

def exemplo_detectar_bug_3():
    """
    Exemplo de como detectar Bug 3: calcular_total() não considera quantidade
    
    ESTE TESTE DEVE FALHAR porque o bug ignora a quantidade
    """
    carrinho = CarrinhoDeCompras()
    
    # Usar dados específicos para Bug 3
    produtos_multiplos = obter_dados_bug_3()
    
    for nome, preco, quantidade in produtos_multiplos:
        carrinho_teste = CarrinhoDeCompras()
        carrinho_teste.adicionar_produto(nome, preco, quantidade)
        
        total_calculado = carrinho_teste.calcular_total()
        total_esperado = preco * quantidade
        
        print(f"Produto: {nome}")
        print(f"Preço unitário: {preco}, Quantidade: {quantidade}")
        print(f"Total calculado: {total_calculado}")
        print(f"Total esperado: {total_esperado}")
        
        if total_calculado != total_esperado:
            print("❌ BUG DETECTADO: Total não considera quantidade!")
        else:
            print("✅ Cálculo correto")
        print("-" * 40)


# ============================================================================
# EXEMPLOS PARA DETECTAR BUG 4: aplicar_cupom() não valida percentual > 100
# ============================================================================

def exemplo_detectar_bug_4():
    """
    Exemplo de como detectar Bug 4: aplicar_cupom() não valida percentuais > 100
    
    ESTE TESTE DEVE FALHAR porque o bug aceita percentuais inválidos
    """
    carrinho = CarrinhoDeCompras()
    
    # Usar dados específicos para Bug 4
    cupons_invalidos = obter_dados_bug_4()
    
    for codigo, percentual in cupons_invalidos:
        print(f"Testando cupom: {codigo} com {percentual}%")
        
        try:
            with pytest.raises(ValueError, match="percentual.*100"):
                carrinho.aplicar_cupom(percentual)
            print("✅ Validação funcionou corretamente")
        except AssertionError:
            print("❌ BUG DETECTADO: Percentual > 100% foi aceito!")


# ============================================================================
# EXEMPLOS PARA DETECTAR BUG 5: total_com_desconto() cálculo incorreto
# ============================================================================

def exemplo_detectar_bug_5():
    """
    Exemplo de como detectar Bug 5: total_com_desconto() subtrai valor absoluto
    
    ESTE TESTE DEVE FALHAR porque o bug calcula desconto incorretamente
    """
    # Usar dados específicos para Bug 5
    cenarios = obter_dados_bug_5()
    
    for nome, quantidade, preco, percentual, total_esperado in cenarios:
        carrinho = CarrinhoDeCompras()
        carrinho.adicionar_produto(nome, preco, quantidade)
        carrinho.aplicar_cupom(percentual)
        
        total_com_desconto = carrinho.total_com_desconto()
        
        print(f"Cenário: {nome}")
        print(f"Preço: {preco}, Quantidade: {quantidade}, Desconto: {percentual}%")
        print(f"Total com desconto calculado: {total_com_desconto}")
        print(f"Total com desconto esperado: {total_esperado}")
        
        if abs(total_com_desconto - total_esperado) > 0.01:  # Tolerância para float
            print("❌ BUG DETECTADO: Cálculo de desconto incorreto!")
        else:
            print("✅ Cálculo de desconto correto")
        print("-" * 40)


# ============================================================================
# EXEMPLOS PARA DETECTAR BUG 6: esvaziar_carrinho() define itens como None
# ============================================================================

def exemplo_detectar_bug_6():
    """
    Exemplo de como detectar Bug 6: esvaziar_carrinho() define itens como None
    
    ESTE TESTE DEVE FALHAR porque o bug quebra a estrutura do carrinho
    """
    carrinho = CarrinhoDeCompras()
    
    # Adicionar alguns produtos
    carrinho.adicionar_produto("Produto1", 100.0, 1)
    carrinho.adicionar_produto("Produto2", 200.0, 2)
    
    print("Antes de esvaziar:")
    print(f"Itens: {carrinho.itens}")
    print(f"Tipo de itens: {type(carrinho.itens)}")
    
    # Esvaziar carrinho
    carrinho.esvaziar_carrinho()
    
    print("Após esvaziar:")
    print(f"Itens: {carrinho.itens}")
    print(f"Tipo de itens: {type(carrinho.itens)}")
    
    # Verificar se itens é uma lista vazia
    if carrinho.itens != []:
        print("❌ BUG DETECTADO: itens não é uma lista vazia!")
    
    if not isinstance(carrinho.itens, list):
        print("❌ BUG DETECTADO: itens não é uma lista!")
    
    # Tentar adicionar produto após esvaziar (deve funcionar)
    produtos_teste = obter_dados_bug_6()
    
    try:
        for nome, preco, quantidade in produtos_teste:
            carrinho.adicionar_produto(nome, preco, quantidade)
        print("✅ Conseguiu adicionar produtos após esvaziar")
    except AttributeError as e:
        print(f"❌ BUG DETECTADO: Erro ao adicionar após esvaziar: {e}")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")


# ============================================================================
# EXEMPLO DE USO DOS GERADORES
# ============================================================================

def exemplo_usar_geradores():
    """
    Exemplo de como usar as funções geradoras para criar testes variados
    """
    print("=== EXEMPLOS DE GERADORES ===")
    
    # Gerar produtos válidos aleatórios
    print("\nProdutos válidos gerados:")
    for i in range(3):
        produto = gerar_produto_valido()
        print(f"  {produto}")
    
    # Gerar cupom inválido
    print("\nCupom inválido gerado:")
    cupom_invalido = gerar_cupom_invalido()
    print(f"  {cupom_invalido}")
    
    # Usar dados fixos
    print("\nPrimeiros 3 produtos válidos fixos:")
    for produto in PRODUTOS_VALIDOS[:3]:
        print(f"  {produto}")
    
    print("\nPrimeiros 2 cupons válidos fixos:")
    for cupom in CUPONS_VALIDOS[:2]:
        print(f"  {cupom}")


# ============================================================================
# FUNÇÃO PRINCIPAL PARA DEMONSTRAÇÃO
# ============================================================================

def executar_exemplos():
    """
    Executa todos os exemplos de detecção de bugs
    
    IMPORTANTE: Esta função é apenas para demonstração.
    Em testes reais, cada exemplo seria um teste separado.
    """
    print("=" * 60)
    print("EXEMPLOS DE DETECÇÃO DE BUGS - CarrinhoDeCompras")
    print("=" * 60)
    
    print("\n1. DETECTANDO BUG 1: Quantidade negativa")
    print("-" * 40)
    exemplo_detectar_bug_1()
    
    print("\n2. DETECTANDO BUG 2: remover_produto() sempre True")
    print("-" * 40)
    exemplo_detectar_bug_2()
    
    print("\n3. DETECTANDO BUG 3: Total não considera quantidade")
    print("-" * 40)
    exemplo_detectar_bug_3()
    
    print("\n4. DETECTANDO BUG 4: Cupom > 100% aceito")
    print("-" * 40)
    exemplo_detectar_bug_4()
    
    print("\n5. DETECTANDO BUG 5: Cálculo de desconto incorreto")
    print("-" * 40)
    exemplo_detectar_bug_5()
    
    print("\n6. DETECTANDO BUG 6: esvaziar_carrinho() quebra estrutura")
    print("-" * 40)
    exemplo_detectar_bug_6()
    
    print("\n7. EXEMPLOS DE GERADORES")
    print("-" * 40)
    exemplo_usar_geradores()
    
    print("\n" + "=" * 60)
    print("DEMONSTRAÇÃO CONCLUÍDA")
    print("=" * 60)


if __name__ == "__main__":
    executar_exemplos()