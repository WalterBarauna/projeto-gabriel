"""
Gerador simples de dados de teste para CarrinhoDeCompras

Este módulo fornece funções e conjuntos de dados fixos para facilitar
a criação de testes que detectem os 6 bugs propositais implementados
na classe CarrinhoDeCompras.

Bugs que devem ser detectados:
1. adicionar_produto() não valida quantidade negativa
2. remover_produto() sempre retorna True
3. calcular_total() não considera quantidade dos produtos
4. aplicar_cupom() não valida percentuais > 100
5. total_com_desconto() subtrai valor absoluto em vez de percentual
6. esvaziar_carrinho() define itens como None
"""

import random
from typing import List, Tuple, Dict, Any


# ============================================================================
# CONJUNTOS DE DADOS FIXOS PARA CENÁRIOS CONHECIDOS
# ============================================================================

# Produtos válidos para testes básicos
PRODUTOS_VALIDOS = [
    ("Notebook", 2500.00, 1),
    ("Mouse", 50.00, 2),
    ("Teclado", 150.00, 1),
    ("Monitor", 800.00, 1),
    ("HD Externo", 300.00, 3),
    ("Webcam", 120.00, 1),
    ("Impressora", 450.00, 2),
    ("Pen Drive", 25.00, 5),
]

# Produtos com quantidade > 1 para detectar Bug 3 (cálculo de total)
PRODUTOS_QUANTIDADE_MULTIPLA = [
    ("Mouse Gamer", 100.00, 3),      # Total esperado: 300.00
    ("Cabo USB", 15.00, 10),         # Total esperado: 150.00
    ("Pilha AA", 2.50, 8),           # Total esperado: 20.00
    ("Adaptador", 35.00, 4),         # Total esperado: 140.00
]

# Produtos com dados inválidos para detectar Bug 1 (quantidade negativa)
PRODUTOS_QUANTIDADE_NEGATIVA = [
    ("Produto A", 100.00, -1),
    ("Produto B", 50.00, -5),
    ("Produto C", 200.00, -10),
]

# Produtos com preços negativos (validação que funciona corretamente)
PRODUTOS_PRECO_NEGATIVO = [
    ("Produto X", -100.00, 1),
    ("Produto Y", -50.00, 2),
]

# Cupons válidos
CUPONS_VALIDOS = [
    ("DESC5", 5),
    ("DESC10", 10),
    ("DESC15", 15),
    ("DESC25", 25),
    ("DESC50", 50),
]

# Cupons inválidos para detectar Bug 4 (percentual > 100)
CUPONS_INVALIDOS = [
    ("DESC150", 150),
    ("DESC200", 200),
    ("SUPER_DESC", 999),
]

# Cupons negativos (validação que funciona corretamente)
CUPONS_NEGATIVOS = [
    ("INVALID1", -10),
    ("INVALID2", -50),
]

# Cenários para detectar Bug 5 (cálculo incorreto de desconto)
CENARIOS_DESCONTO = [
    # (produto, quantidade, preco_unitario, percentual_desconto, total_esperado)
    ("Produto A", 1, 100.00, 10, 90.00),    # 100 - (100 * 0.10) = 90
    ("Produto B", 2, 50.00, 20, 80.00),     # 100 - (100 * 0.20) = 80
    ("Produto C", 1, 200.00, 15, 170.00),   # 200 - (200 * 0.15) = 170
    ("Produto D", 3, 30.00, 25, 67.50),     # 90 - (90 * 0.25) = 67.50
]


# ============================================================================
# FUNÇÕES GERADORAS SIMPLES
# ============================================================================

def gerar_produto_valido() -> Tuple[str, float, int]:
    """
    Gera um produto válido aleatório.
    
    Returns:
        Tuple[str, float, int]: (nome, preco, quantidade)
    """
    nomes = [
        "Produto A", "Produto B", "Produto C", "Item X", "Item Y", 
        "Gadget 1", "Gadget 2", "Acessório", "Componente", "Ferramenta"
    ]
    
    nome = random.choice(nomes)
    preco = round(random.uniform(10.0, 1000.0), 2)
    quantidade = random.randint(1, 10)
    
    return (nome, preco, quantidade)


def gerar_produto_quantidade_multipla() -> Tuple[str, float, int]:
    """
    Gera um produto com quantidade > 1 para testar cálculo de total.
    
    Returns:
        Tuple[str, float, int]: (nome, preco, quantidade > 1)
    """
    nome = f"Produto_{random.randint(1, 100)}"
    preco = round(random.uniform(5.0, 200.0), 2)
    quantidade = random.randint(2, 20)  # Sempre > 1
    
    return (nome, preco, quantidade)


def gerar_cupom_valido() -> Tuple[str, int]:
    """
    Gera um cupom válido aleatório.
    
    Returns:
        Tuple[str, int]: (codigo, percentual entre 0 e 100)
    """
    codigo = f"DESC{random.randint(1, 99)}"
    percentual = random.randint(5, 95)  # Entre 5% e 95%
    
    return (codigo, percentual)


def gerar_cupom_invalido() -> Tuple[str, int]:
    """
    Gera um cupom inválido (percentual > 100) para testar validação.
    
    Returns:
        Tuple[str, int]: (codigo, percentual > 100)
    """
    codigo = f"INVALID{random.randint(1, 99)}"
    percentual = random.randint(101, 500)  # Sempre > 100
    
    return (codigo, percentual)


def gerar_lista_produtos(tamanho: int = 5) -> List[Tuple[str, float, int]]:
    """
    Gera uma lista de produtos válidos.
    
    Args:
        tamanho (int): Número de produtos a gerar
        
    Returns:
        List[Tuple[str, float, int]]: Lista de produtos
    """
    produtos = []
    for i in range(tamanho):
        nome = f"Produto_{i+1}"
        preco = round(random.uniform(20.0, 500.0), 2)
        quantidade = random.randint(1, 5)
        produtos.append((nome, preco, quantidade))
    
    return produtos


# ============================================================================
# CONJUNTOS DE DADOS ESPECÍFICOS PARA DETECTAR CADA BUG
# ============================================================================

def obter_dados_bug_1() -> List[Tuple[str, float, int]]:
    """
    Retorna dados para detectar Bug 1: quantidade negativa não validada.
    
    Returns:
        List[Tuple[str, float, int]]: Produtos com quantidade negativa
    """
    return PRODUTOS_QUANTIDADE_NEGATIVA.copy()


def obter_dados_bug_2() -> List[str]:
    """
    Retorna nomes de produtos inexistentes para detectar Bug 2.
    
    Returns:
        List[str]: Nomes de produtos que não existem no carrinho
    """
    return [
        "Produto_Inexistente_1",
        "Produto_Inexistente_2", 
        "Item_Fantasma",
        "Produto_Removido",
        "Item_Nao_Adicionado"
    ]


def obter_dados_bug_3() -> List[Tuple[str, float, int]]:
    """
    Retorna produtos com quantidade > 1 para detectar Bug 3.
    
    Returns:
        List[Tuple[str, float, int]]: Produtos com quantidade múltipla
    """
    return PRODUTOS_QUANTIDADE_MULTIPLA.copy()


def obter_dados_bug_4() -> List[Tuple[str, int]]:
    """
    Retorna cupons inválidos para detectar Bug 4.
    
    Returns:
        List[Tuple[str, int]]: Cupons com percentual > 100
    """
    return CUPONS_INVALIDOS.copy()


def obter_dados_bug_5() -> List[Tuple[str, int, float, int, float]]:
    """
    Retorna cenários para detectar Bug 5: cálculo incorreto de desconto.
    
    Returns:
        List[Tuple]: (nome, quantidade, preco, percentual, total_esperado)
    """
    return CENARIOS_DESCONTO.copy()


def obter_dados_bug_6() -> List[Tuple[str, float, int]]:
    """
    Retorna produtos para testar Bug 6: comportamento após esvaziar carrinho.
    
    Returns:
        List[Tuple[str, float, int]]: Produtos para adicionar após esvaziar
    """
    return [
        ("Produto_Pos_Esvaziar_1", 100.00, 1),
        ("Produto_Pos_Esvaziar_2", 200.00, 2),
        ("Item_Teste_Esvaziar", 50.00, 3),
    ]


# ============================================================================
# FUNÇÕES AUXILIARES PARA TESTES
# ============================================================================

def calcular_total_esperado(produtos: List[Tuple[str, float, int]]) -> float:
    """
    Calcula o total esperado correto para uma lista de produtos.
    
    Args:
        produtos: Lista de (nome, preco, quantidade)
        
    Returns:
        float: Total esperado (preco * quantidade para cada produto)
    """
    total = 0.0
    for nome, preco, quantidade in produtos:
        total += preco * quantidade
    return round(total, 2)


def calcular_desconto_esperado(total: float, percentual: int) -> float:
    """
    Calcula o valor com desconto esperado correto.
    
    Args:
        total (float): Total original
        percentual (int): Percentual de desconto (0-100)
        
    Returns:
        float: Total com desconto aplicado corretamente
    """
    return round(total * (1 - percentual / 100), 2)


def criar_carrinho_com_produtos(produtos: List[Tuple[str, float, int]]) -> Dict[str, Any]:
    """
    Cria dados simulados de um carrinho com produtos específicos.
    
    Args:
        produtos: Lista de (nome, preco, quantidade)
        
    Returns:
        Dict: Dados do carrinho simulado para testes
    """
    itens = []
    for nome, preco, quantidade in produtos:
        item = {
            "nome": nome,
            "preco": preco,
            "quantidade": quantidade
        }
        itens.append(item)
    
    return {
        "itens": itens,
        "desconto": 0,
        "total_esperado": calcular_total_esperado(produtos)
    }


# ============================================================================
# CONSTANTES PARA TESTES RÁPIDOS
# ============================================================================

# Produto simples para testes básicos
PRODUTO_SIMPLES = ("Produto_Teste", 100.00, 1)

# Produto com quantidade múltipla
PRODUTO_MULTIPLO = ("Produto_Multiplo", 50.00, 3)

# Cupom padrão para testes
CUPOM_PADRAO = ("DESC10", 10)

# Cupom inválido padrão
CUPOM_INVALIDO_PADRAO = ("INVALID", 150)