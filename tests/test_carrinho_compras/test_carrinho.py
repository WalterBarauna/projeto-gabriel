"""
Testes unitários para a classe CarrinhoDeCompras

Este módulo contém testes automatizados com Pytest para validar o comportamento
da classe CarrinhoDeCompras. Os testes foram projetados para detectar bugs
propositais implementados para fins educacionais.

Bugs esperados que devem ser detectados pelos testes:
1. adicionar_produto() não valida quantidade negativa
2. remover_produto() sempre retorna True
3. calcular_total() não considera quantidade dos produtos
4. aplicar_cupom() não valida percentuais > 100
5. total_com_desconto() subtrai valor absoluto em vez de percentual
6. esvaziar_carrinho() define itens como None


TESTES ORIGINAIS DO PROJETO ACADÊMICO (Fornecidos no enunciado):
- test_carrinho_inicia_vazio()
- test_adicionar_produto_com_dados_validos()
- test_adicionar_produto_com_preco_negativo()
- test_remover_produto_existente()
- test_remover_produto_inexistente_deve_retornar_false() [Bug 2]
- test_calcular_total_com_um_item()
- test_calcular_total_considerando_quantidade() [Bug 3]
- test_aplicar_cupom_valido()
- test_total_com_desconto_percentual() [Bug 5]
- test_esvaziar_carrinho() [Bug 6]

TESTES EXPANDIDOS (Adicionados conforme desafios propostos):
- test_adicionar_produto_com_quantidade_negativa() [Bug 1]
- test_adicionar_produto_com_quantidade_zero()
- test_calcular_total_com_multiplos_produtos() [Bug 3]
- test_calcular_total_carrinho_vazio()
- test_aplicar_cupom_negativo()
- test_aplicar_cupom_acima_de_100() [Bug 4]
- test_total_com_desconto_sem_cupom()
- test_comportamento_apos_esvaziar_carrinho() [Bug 6]
- test_total_apos_esvaziar_carrinho() [Bug 6]
- test_estrutura_interna_consistente()
- test_multiplos_produtos_mesmo_nome()
- test_desconto_preservado_apos_operacoes()

Os testes originais do projeto acadêmico incluíam alguns que detectam bugs propositais,
enquanto os testes expandidos cobrem os desafios sugeridos e cenários adicionais
para garantir cobertura completa da funcionalidade.
"""

import pytest
from src.carrinho_compras.carrinho import CarrinhoDeCompras


def test_carrinho_inicia_vazio():
    """Testa se o carrinho é inicializado vazio."""
    carrinho = CarrinhoDeCompras()
    assert carrinho.itens == []


def test_adicionar_produto_com_dados_validos():
    """Testa adição de produto com dados válidos."""
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Mouse", 100.0, 2)
    
    assert len(carrinho.itens) == 1
    assert carrinho.itens[0]["nome"] == "Mouse"
    assert carrinho.itens[0]["preco"] == 100.0
    assert carrinho.itens[0]["quantidade"] == 2


def test_adicionar_produto_com_preco_negativo():
    """Testa se preço negativo gera exceção."""
    carrinho = CarrinhoDeCompras()
    
    with pytest.raises(ValueError):
        carrinho.adicionar_produto("Teclado", -50.0, 1)

# (DESAFIO)
# ====================================================================================
def test_adicionar_produto_com_quantidade_negativa():
    """
    Testa se quantidade negativa gera exceção.
    
    ESTE TESTE DEVE FALHAR devido ao Bug 1:
    adicionar_produto() não valida quantidade negativa
    """
    carrinho = CarrinhoDeCompras()
    
    with pytest.raises(ValueError):
        carrinho.adicionar_produto("Produto", 100.0, -1)


def test_adicionar_produto_com_quantidade_zero():
    """Testa se quantidade zero é aceita."""
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Produto", 100.0, 0)
    
    assert len(carrinho.itens) == 1
    assert carrinho.itens[0]["quantidade"] == 0


def test_remover_produto_existente():
    """Testa remoção de produto existente."""
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Monitor", 800.0, 1)
    
    resultado = carrinho.remover_produto("Monitor")
    
    assert resultado is True
    assert carrinho.itens == []


def test_remover_produto_inexistente_deve_retornar_false():
    """
    Testa se remoção de produto inexistente retorna False.
    
    ESTE TESTE DEVE FALHAR devido ao Bug 2:
    remover_produto() sempre retorna True
    """
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Notebook", 3000.0, 1)
    
    resultado = carrinho.remover_produto("Impressora")
    
    assert resultado is False


def test_calcular_total_com_um_item():
    """Testa cálculo de total com um item."""
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Cadeira", 500.0, 1)
    
    assert carrinho.calcular_total() == 500.0


def test_calcular_total_considerando_quantidade():
    """
    Testa se o cálculo do total considera a quantidade.
    
    ESTE TESTE DEVE FALHAR devido ao Bug 3:
    calcular_total() não considera quantidade dos produtos
    """
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Pen Drive", 50.0, 3)
    
    assert carrinho.calcular_total() == 150.0


def test_calcular_total_com_multiplos_produtos():
    """
    Testa cálculo de total com múltiplos produtos.
    
    ESTE TESTE DEVE FALHAR devido ao Bug 3:
    calcular_total() não considera quantidade dos produtos
    """
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Mouse", 100.0, 2)
    carrinho.adicionar_produto("Teclado", 200.0, 1)
    
    # Total esperado: (100 * 2) + (200 * 1) = 400
    assert carrinho.calcular_total() == 400.0


def test_calcular_total_carrinho_vazio():
    """Testa cálculo de total com carrinho vazio."""
    carrinho = CarrinhoDeCompras()
    
    assert carrinho.calcular_total() == 0.0


def test_aplicar_cupom_valido():
    """Testa aplicação de cupom válido."""
    carrinho = CarrinhoDeCompras()
    carrinho.aplicar_cupom(10)
    
    assert carrinho.desconto == 10


def test_aplicar_cupom_negativo():
    """Testa se cupom negativo gera exceção."""
    carrinho = CarrinhoDeCompras()
    
    with pytest.raises(ValueError):
        carrinho.aplicar_cupom(-10)


def test_aplicar_cupom_acima_de_100():
    """
    Testa se cupom acima de 100% gera exceção.
    
    ESTE TESTE DEVE FALHAR devido ao Bug 4:
    aplicar_cupom() não valida percentuais > 100
    """
    carrinho = CarrinhoDeCompras()
    
    with pytest.raises(ValueError):
        carrinho.aplicar_cupom(150)


def test_total_com_desconto_percentual():
    """
    Testa cálculo de total com desconto percentual.
    
    ESTE TESTE DEVE FALHAR devido ao Bug 5:
    total_com_desconto() subtrai valor absoluto em vez de percentual
    """
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("HD Externo", 200.0, 1)
    carrinho.aplicar_cupom(10)
    
    # Total esperado: 200 - (200 * 10/100) = 180
    assert carrinho.total_com_desconto() == 180.0


def test_total_com_desconto_sem_cupom():
    """Testa total com desconto quando nenhum cupom foi aplicado."""
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Produto", 100.0, 1)
    
    # Sem cupom, total com desconto deve ser igual ao total normal
    assert carrinho.total_com_desconto() == carrinho.calcular_total()


def test_esvaziar_carrinho():
    """
    Testa esvaziamento do carrinho.
    
    ESTE TESTE DEVE FALHAR devido ao Bug 6:
    esvaziar_carrinho() define itens como None
    """
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Webcam", 250.0, 1)
    
    carrinho.esvaziar_carrinho()
    
    assert carrinho.itens == []


def test_comportamento_apos_esvaziar_carrinho():
    """
    Testa se é possível adicionar produtos após esvaziar o carrinho.
    
    ESTE TESTE DEVE FALHAR devido ao Bug 6:
    esvaziar_carrinho() define itens como None, causando AttributeError
    """
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Produto1", 100.0, 1)
    carrinho.esvaziar_carrinho()
    
    # Deve ser possível adicionar produtos após esvaziar
    carrinho.adicionar_produto("Produto2", 200.0, 1)
    
    assert len(carrinho.itens) == 1
    assert carrinho.itens[0]["nome"] == "Produto2"


def test_total_apos_esvaziar_carrinho():
    """
    Testa se o total é zero após esvaziar o carrinho.
    
    ESTE TESTE DEVE FALHAR devido ao Bug 6:
    esvaziar_carrinho() define itens como None, causando TypeError
    """
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Produto", 100.0, 1)
    carrinho.esvaziar_carrinho()
    
    assert carrinho.calcular_total() == 0.0


def test_estrutura_interna_consistente():
    """
    Testa se a estrutura interna do carrinho permanece consistente
    após várias operações.
    """
    carrinho = CarrinhoDeCompras()
    
    # Adicionar produtos
    carrinho.adicionar_produto("Produto1", 100.0, 2)
    carrinho.adicionar_produto("Produto2", 200.0, 1)
    
    # Verificar estrutura
    assert isinstance(carrinho.itens, list)
    assert len(carrinho.itens) == 2
    
    # Remover um produto
    carrinho.remover_produto("Produto1")
    
    # Verificar estrutura ainda é consistente
    assert isinstance(carrinho.itens, list)
    assert len(carrinho.itens) == 1
    
    # Aplicar cupom
    carrinho.aplicar_cupom(10)
    assert isinstance(carrinho.desconto, (int, float))
    assert 0 <= carrinho.desconto <= 100


def test_multiplos_produtos_mesmo_nome():
    """
    Testa comportamento com múltiplos produtos de mesmo nome.
    Produtos com mesmo nome devem ser tratados como itens separados.
    """
    carrinho = CarrinhoDeCompras()
    
    # Adicionar dois produtos com mesmo nome
    carrinho.adicionar_produto("Mouse", 50.0, 1)
    carrinho.adicionar_produto("Mouse", 60.0, 2)
    
    # Devem ser tratados como itens separados
    assert len(carrinho.itens) == 2
    assert carrinho.itens[0]["preco"] == 50.0
    assert carrinho.itens[1]["preco"] == 60.0


def test_desconto_preservado_apos_operacoes():
    """Testa se o desconto é preservado após outras operações."""
    carrinho = CarrinhoDeCompras()
    
    # Aplicar desconto
    carrinho.aplicar_cupom(15)
    
    # Realizar outras operações
    carrinho.adicionar_produto("Produto", 100.0, 1)
    carrinho.remover_produto("Produto")
    
    # Desconto deve ser preservado
    assert carrinho.desconto == 15