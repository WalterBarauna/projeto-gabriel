# Guia de Uso - Dados de Teste para CarrinhoDeCompras

Este guia explica como usar o módulo `dados_teste.py` para criar testes eficazes que detectem os 6 bugs propositais implementados na classe CarrinhoDeCompras.

## Visão Geral

O módulo `dados_teste.py` fornece:
- **Conjuntos de dados fixos** para cenários conhecidos
- **Funções geradoras simples** para criar dados variados
- **Dados específicos** configurados para detectar cada bug
- **Funções auxiliares** para cálculos esperados

## Bugs Propositais a Detectar

1. **Bug 1**: `adicionar_produto()` não valida quantidade negativa
2. **Bug 2**: `remover_produto()` sempre retorna True
3. **Bug 3**: `calcular_total()` não considera quantidade dos produtos
4. **Bug 4**: `aplicar_cupom()` não valida percentuais > 100
5. **Bug 5**: `total_com_desconto()` subtrai valor absoluto em vez de percentual
6. **Bug 6**: `esvaziar_carrinho()` define itens como None

## Como Usar

### 1. Importar o Módulo

```python
from tests.test_carrinho_compras.dados_teste import (
    obter_dados_bug_1,
    obter_dados_bug_2,
    obter_dados_bug_3,
    obter_dados_bug_4,
    obter_dados_bug_5,
    obter_dados_bug_6,
    calcular_total_esperado,
    calcular_desconto_esperado,
    PRODUTOS_VALIDOS,
    CUPONS_VALIDOS
)
```

### 2. Detectar Bug 1 - Quantidade Negativa

```python
def test_bug_1_quantidade_negativa():
    """Detecta Bug 1: quantidade negativa aceita"""
    carrinho = CarrinhoDeCompras()
    
    # Usar dados específicos para Bug 1
    produtos_invalidos = obter_dados_bug_1()
    
    for nome, preco, quantidade in produtos_invalidos:
        # Este teste deve falhar devido ao bug
        with pytest.raises(ValueError):
            carrinho.adicionar_produto(nome, preco, quantidade)
```

### 3. Detectar Bug 2 - Remoção Sempre True

```python
def test_bug_2_remocao_sempre_true():
    """Detecta Bug 2: remover_produto() sempre retorna True"""
    carrinho = CarrinhoDeCompras()
    
    # Usar dados específicos para Bug 2
    produtos_inexistentes = obter_dados_bug_2()
    
    for nome_inexistente in produtos_inexistentes:
        # Este teste deve falhar devido ao bug
        resultado = carrinho.remover_produto(nome_inexistente)
        assert resultado is False  # Deveria ser False, mas bug retorna True
```

### 4. Detectar Bug 3 - Total Sem Quantidade

```python
def test_bug_3_total_sem_quantidade():
    """Detecta Bug 3: total não considera quantidade"""
    carrinho = CarrinhoDeCompras()
    
    # Usar dados específicos para Bug 3
    produtos_multiplos = obter_dados_bug_3()
    
    for nome, preco, quantidade in produtos_multiplos:
        carrinho_teste = CarrinhoDeCompras()
        carrinho_teste.adicionar_produto(nome, preco, quantidade)
        
        total_calculado = carrinho_teste.calcular_total()
        total_esperado = preco * quantidade
        
        # Este teste deve falhar devido ao bug
        assert total_calculado == total_esperado
```

### 5. Detectar Bug 4 - Cupom Inválido

```python
def test_bug_4_cupom_invalido():
    """Detecta Bug 4: cupom > 100% aceito"""
    carrinho = CarrinhoDeCompras()
    
    # Usar dados específicos para Bug 4
    cupons_invalidos = obter_dados_bug_4()
    
    for codigo, percentual in cupons_invalidos:
        # Este teste deve falhar devido ao bug
        with pytest.raises(ValueError):
            carrinho.aplicar_cupom(percentual)
```

### 6. Detectar Bug 5 - Desconto Incorreto

```python
def test_bug_5_desconto_incorreto():
    """Detecta Bug 5: cálculo de desconto incorreto"""
    # Usar dados específicos para Bug 5
    cenarios = obter_dados_bug_5()
    
    for nome, quantidade, preco, percentual, total_esperado in cenarios:
        carrinho = CarrinhoDeCompras()
        carrinho.adicionar_produto(nome, preco, quantidade)
        carrinho.aplicar_cupom(percentual)
        
        total_com_desconto = carrinho.total_com_desconto()
        
        # Este teste deve falhar devido ao bug
        assert abs(total_com_desconto - total_esperado) < 0.01
```

### 7. Detectar Bug 6 - Esvaziar Quebra Estrutura

```python
def test_bug_6_esvaziar_quebra_estrutura():
    """Detecta Bug 6: esvaziar_carrinho() define itens como None"""
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Produto", 100.0, 1)
    
    carrinho.esvaziar_carrinho()
    
    # Verificar se itens é lista vazia (deve falhar devido ao bug)
    assert carrinho.itens == []
    assert isinstance(carrinho.itens, list)
    
    # Tentar adicionar produto após esvaziar (deve falhar devido ao bug)
    produtos_teste = obter_dados_bug_6()
    for nome, preco, quantidade in produtos_teste:
        carrinho.adicionar_produto(nome, preco, quantidade)
```

## Funções Auxiliares

### Calcular Valores Esperados

```python
# Calcular total esperado correto
produtos = [("Mouse", 50.0, 3), ("Teclado", 100.0, 2)]
total_esperado = calcular_total_esperado(produtos)  # 350.0

# Calcular desconto esperado correto
total_com_desconto = calcular_desconto_esperado(200.0, 10)  # 180.0
```

### Usar Geradores para Variação

```python
from tests.test_carrinho_compras.dados_teste import (
    gerar_produto_valido,
    gerar_cupom_invalido,
    gerar_lista_produtos
)

# Gerar produto aleatório válido
produto = gerar_produto_valido()  # ("Produto A", 150.50, 3)

# Gerar cupom inválido
cupom = gerar_cupom_invalido()  # ("INVALID42", 250)

# Gerar lista de produtos
produtos = gerar_lista_produtos(5)  # Lista com 5 produtos
```

## Conjuntos de Dados Fixos

### Produtos Pré-definidos

```python
from tests.test_carrinho_compras.dados_teste import (
    PRODUTOS_VALIDOS,
    PRODUTOS_QUANTIDADE_MULTIPLA,
    CUPONS_VALIDOS,
    CUPONS_INVALIDOS
)

# Usar produtos válidos fixos
for nome, preco, quantidade in PRODUTOS_VALIDOS:
    carrinho.adicionar_produto(nome, preco, quantidade)

# Usar cupons válidos fixos
for codigo, percentual in CUPONS_VALIDOS:
    carrinho.aplicar_cupom(percentual)
```

## Exemplo Completo de Teste

```python
import pytest
from src.carrinho_compras.carrinho import CarrinhoDeCompras
from tests.test_carrinho_compras.dados_teste import *

def test_detectar_todos_os_bugs():
    """Exemplo de teste que detecta múltiplos bugs"""
    
    # Bug 1: Quantidade negativa
    carrinho = CarrinhoDeCompras()
    produtos_invalidos = obter_dados_bug_1()
    
    for nome, preco, quantidade in produtos_invalidos[:1]:  # Testar apenas 1
        with pytest.raises(ValueError):
            carrinho.adicionar_produto(nome, preco, quantidade)
    
    # Bug 3: Total sem quantidade
    carrinho = CarrinhoDeCompras()
    nome, preco, quantidade = PRODUTOS_QUANTIDADE_MULTIPLA[0]
    carrinho.adicionar_produto(nome, preco, quantidade)
    
    total_esperado = calcular_total_esperado([(nome, preco, quantidade)])
    assert carrinho.calcular_total() == total_esperado
    
    # Bug 5: Desconto incorreto
    carrinho.aplicar_cupom(10)
    total_com_desconto_esperado = calcular_desconto_esperado(total_esperado, 10)
    assert abs(carrinho.total_com_desconto() - total_com_desconto_esperado) < 0.01
```

## Dicas de Uso

1. **Comece com dados fixos** para cenários conhecidos
2. **Use geradores** para aumentar a cobertura de testes
3. **Combine múltiplos bugs** em testes integrados quando apropriado
4. **Verifique valores esperados** usando as funções auxiliares
5. **Teste um bug por vez** para facilitar a identificação
6. **Use os exemplos** em `exemplos_uso_dados.py` como referência

## Estrutura dos Dados

### Formato de Produto
```python
(nome: str, preco: float, quantidade: int)
# Exemplo: ("Mouse", 50.00, 2)
```

### Formato de Cupom
```python
(codigo: str, percentual: int)
# Exemplo: ("DESC10", 10)
```

### Formato de Cenário de Desconto
```python
(nome: str, quantidade: int, preco: float, percentual: int, total_esperado: float)
# Exemplo: ("Produto A", 1, 100.00, 10, 90.00)
```

Este guia fornece tudo o que você precisa para criar testes eficazes que detectem os bugs propositais do CarrinhoDeCompras!