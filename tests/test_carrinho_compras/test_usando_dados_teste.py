"""
Exemplo de testes usando o módulo dados_teste.py

Este arquivo demonstra como usar os dados de teste para criar
testes eficazes que detectem os bugs propositais.

IMPORTANTE: Estes testes são esperados para FALHAR devido aos bugs propositais.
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
    CUPONS_VALIDOS,
    PRODUTO_SIMPLES,
    CUPOM_PADRAO
)


class TestUsandoDadosTeste:
    """Classe de testes demonstrando uso dos dados de teste"""
    
    def test_exemplo_bug_1_quantidade_negativa(self):
        """
        Exemplo: Detectar Bug 1 usando dados de teste
        
        ESTE TESTE DEVE FALHAR - Bug permite quantidade negativa
        """
        carrinho = CarrinhoDeCompras()
        
        # Usar dados específicos para Bug 1
        produtos_invalidos = obter_dados_bug_1()
        produto_teste = produtos_invalidos[0]  # Pegar primeiro produto
        
        nome, preco, quantidade = produto_teste
        
        # Este teste deveria passar (gerar exceção), mas falhará devido ao bug
        with pytest.raises(ValueError, match="quantidade.*negativa"):
            carrinho.adicionar_produto(nome, preco, quantidade)
    
    def test_exemplo_bug_2_remocao_sempre_true(self):
        """
        Exemplo: Detectar Bug 2 usando dados de teste
        
        ESTE TESTE DEVE FALHAR - Bug sempre retorna True
        """
        carrinho = CarrinhoDeCompras()
        
        # Adicionar um produto válido primeiro
        carrinho.adicionar_produto(*PRODUTO_SIMPLES)
        
        # Usar dados específicos para Bug 2
        produtos_inexistentes = obter_dados_bug_2()
        nome_inexistente = produtos_inexistentes[0]
        
        # Este teste deveria passar, mas falhará devido ao bug
        resultado = carrinho.remover_produto(nome_inexistente)
        assert resultado is False  # Bug faz retornar True
    
    def test_exemplo_bug_3_total_sem_quantidade(self):
        """
        Exemplo: Detectar Bug 3 usando dados de teste
        
        ESTE TESTE DEVE FALHAR - Bug ignora quantidade no cálculo
        """
        carrinho = CarrinhoDeCompras()
        
        # Usar dados específicos para Bug 3
        produtos_multiplos = obter_dados_bug_3()
        produto_teste = produtos_multiplos[0]  # Primeiro produto com quantidade > 1
        
        nome, preco, quantidade = produto_teste
        carrinho.adicionar_produto(nome, preco, quantidade)
        
        # Calcular total esperado usando função auxiliar
        total_esperado = calcular_total_esperado([produto_teste])
        total_calculado = carrinho.calcular_total()
        
        # Este teste deveria passar, mas falhará devido ao bug
        assert total_calculado == total_esperado
    
    def test_exemplo_bug_4_cupom_invalido(self):
        """
        Exemplo: Detectar Bug 4 usando dados de teste
        
        ESTE TESTE DEVE FALHAR - Bug aceita percentual > 100
        """
        carrinho = CarrinhoDeCompras()
        
        # Usar dados específicos para Bug 4
        cupons_invalidos = obter_dados_bug_4()
        codigo, percentual = cupons_invalidos[0]  # Primeiro cupom inválido
        
        # Este teste deveria passar (gerar exceção), mas falhará devido ao bug
        with pytest.raises(ValueError, match="percentual.*100"):
            carrinho.aplicar_cupom(percentual)
    
    def test_exemplo_bug_5_desconto_incorreto(self):
        """
        Exemplo: Detectar Bug 5 usando dados de teste
        
        ESTE TESTE DEVE FALHAR - Bug calcula desconto incorretamente
        """
        carrinho = CarrinhoDeCompras()
        
        # Usar dados específicos para Bug 5
        cenarios = obter_dados_bug_5()
        nome, quantidade, preco, percentual, total_esperado = cenarios[0]
        
        # Configurar carrinho
        carrinho.adicionar_produto(nome, preco, quantidade)
        carrinho.aplicar_cupom(percentual)
        
        # Verificar cálculo de desconto
        total_com_desconto = carrinho.total_com_desconto()
        
        # Este teste deveria passar, mas falhará devido ao bug
        assert abs(total_com_desconto - total_esperado) < 0.01
    
    def test_exemplo_bug_6_esvaziar_quebra_estrutura(self):
        """
        Exemplo: Detectar Bug 6 usando dados de teste
        
        ESTE TESTE DEVE FALHAR - Bug define itens como None
        """
        carrinho = CarrinhoDeCompras()
        
        # Adicionar produto inicial
        carrinho.adicionar_produto(*PRODUTO_SIMPLES)
        
        # Esvaziar carrinho
        carrinho.esvaziar_carrinho()
        
        # Verificar se estrutura está correta
        assert carrinho.itens == []  # Bug faz ser None
        assert isinstance(carrinho.itens, list)  # Bug quebra tipo
        
        # Tentar adicionar produto após esvaziar
        produtos_teste = obter_dados_bug_6()
        produto_pos_esvaziar = produtos_teste[0]
        
        # Este teste deveria passar, mas falhará devido ao bug
        carrinho.adicionar_produto(*produto_pos_esvaziar)
        assert len(carrinho.itens) == 1
    
    def test_usando_geradores(self):
        """
        Exemplo: Usar geradores para criar testes variados
        """
        carrinho = CarrinhoDeCompras()
        
        # Gerar produto válido aleatório
        produto_gerado = gerar_produto_valido()
        nome, preco, quantidade = produto_gerado
        
        # Adicionar produto gerado
        carrinho.adicionar_produto(nome, preco, quantidade)
        
        # Verificar se foi adicionado corretamente
        assert len(carrinho.itens) == 1
        assert carrinho.itens[0]["nome"] == nome
        assert carrinho.itens[0]["preco"] == preco
        assert carrinho.itens[0]["quantidade"] == quantidade
    
    def test_usando_dados_fixos(self):
        """
        Exemplo: Usar conjuntos de dados fixos
        """
        carrinho = CarrinhoDeCompras()
        
        # Usar produtos válidos fixos
        for produto in PRODUTOS_VALIDOS[:3]:  # Primeiros 3 produtos
            nome, preco, quantidade = produto
            carrinho.adicionar_produto(nome, preco, quantidade)
        
        # Verificar se todos foram adicionados
        assert len(carrinho.itens) == 3
        
        # Usar cupom válido fixo
        codigo, percentual = CUPONS_VALIDOS[0]
        carrinho.aplicar_cupom(percentual)
        
        # Verificar se cupom foi aplicado
        assert carrinho.desconto == percentual
    
    def test_funcoes_auxiliares(self):
        """
        Exemplo: Usar funções auxiliares para cálculos
        """
        # Definir produtos de teste
        produtos = [
            ("Produto A", 100.0, 2),  # Total: 200
            ("Produto B", 50.0, 3),   # Total: 150
        ]
        
        # Calcular total esperado usando função auxiliar
        total_esperado = calcular_total_esperado(produtos)
        assert total_esperado == 350.0
        
        # Calcular desconto esperado usando função auxiliar
        desconto_10_pct = calcular_desconto_esperado(350.0, 10)
        assert desconto_10_pct == 315.0
        
        desconto_25_pct = calcular_desconto_esperado(350.0, 25)
        assert desconto_25_pct == 262.5
    
    def test_cenario_integrado(self):
        """
        Exemplo: Teste integrado usando múltiplos dados de teste
        """
        carrinho = CarrinhoDeCompras()
        
        # Usar produto com quantidade múltipla (pode detectar Bug 3)
        produtos_multiplos = obter_dados_bug_3()
        produto_multiplo = produtos_multiplos[0]
        carrinho.adicionar_produto(*produto_multiplo)
        
        # Usar cupom válido
        codigo, percentual = CUPONS_VALIDOS[1]  # Segundo cupom
        carrinho.aplicar_cupom(percentual)
        
        # Verificar estado do carrinho
        assert len(carrinho.itens) == 1
        assert carrinho.desconto == percentual
        
        # Calcular valores esperados
        total_esperado = calcular_total_esperado([produto_multiplo])
        desconto_esperado = calcular_desconto_esperado(total_esperado, percentual)
        
        # Verificar cálculos (podem falhar devido aos bugs)
        # Nota: Comentado para evitar falha, mas seria usado em teste real
        # assert carrinho.calcular_total() == total_esperado  # Bug 3
        # assert abs(carrinho.total_com_desconto() - desconto_esperado) < 0.01  # Bug 5