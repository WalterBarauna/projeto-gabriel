# Documento de Design Técnico - Sistema CarrinhoDeCompras

## Visão Geral

Este documento especifica o design técnico para o módulo CarrinhoDeCompras, um sistema educacional de carrinho de compras para e-commerce desenvolvido para o curso Técnico em Informática - UC-13 Teste de Software do Senac.

**IMPORTANTE**: Este é um projeto acadêmico onde a implementação DEVE conter bugs propositais para que os estudantes pratiquem identificação de defeitos através de testes automatizados simples e diretos com Pytest.

### Objetivos Educacionais

O sistema foi projetado para:
- Ensinar técnicas de teste automatizado com Pytest
- Demonstrar a importância da validação de regras de negócio
- Permitir que estudantes identifiquem defeitos através de testes
- Praticar análise de comportamento esperado vs. implementação real

### Contexto do Projeto

A classe CarrinhoDeCompras simula um carrinho de compras básico com funcionalidades essenciais como adicionar/remover produtos, calcular totais e aplicar descontos. O código será entregue com falhas propositais que os estudantes devem descobrir através de testes sistemáticos.

## Arquitetura

### Arquitetura da Classe Principal

O sistema é baseado em uma única classe `CarrinhoDeCompras` que encapsula todo o comportamento do carrinho de compras:

```python
class CarrinhoDeCompras:
    def __init__(self):
        self.itens = []      # Lista de produtos no carrinho
        self.desconto = 0    # Percentual de desconto aplicado
    
    # Métodos principais (com bugs propositais documentados)
    def adicionar_produto(self, nome, preco, quantidade=1)
    def remover_produto(self, nome)
    def calcular_total(self)
    def aplicar_cupom(self, percentual)
    def total_com_desconto(self)
    def esvaziar_carrinho(self)
```

### Padrões Arquiteturais

- **Encapsulamento**: Todos os dados e operações estão encapsulados na classe CarrinhoDeCompras
- **Estado Interno**: O carrinho mantém estado através dos atributos `itens` e `desconto`
- **Interface Simples**: Métodos públicos fornecem uma API clara para operações do carrinho

## Componentes e Interfaces

### Estrutura de Dados dos Produtos

Cada produto no carrinho é representado por um dicionário com a seguinte estrutura:

```python
produto = {
    "nome": str,        # Nome identificador do produto
    "preco": float,     # Preço unitário (deve ser >= 0)
    "quantidade": int   # Quantidade do produto (deve ser >= 0)
}
```

### Interface Pública da Classe

#### Método: `__init__(self)`
**Comportamento Esperado**: Inicializa o carrinho com lista vazia e desconto zero
**Status**: ✅ Implementação correta

#### Método: `adicionar_produto(self, nome, preco, quantidade=1)`
**Comportamento Esperado**: 
- Adiciona produto ao carrinho com validação de preço não-negativo
- Deve validar quantidade não-negativa
- Deve criar dicionário com nome, preço e quantidade

**🐛 Bug Proposital Identificado**: 
- Não valida quantidade negativa (permite valores < 0)
- **Impacto**: Permite adicionar produtos com quantidade inválida

#### Método: `remover_produto(self, nome)`
**Comportamento Esperado**: 
- Remove produto existente e retorna True
- Retorna False se produto não existe

**🐛 Bug Proposital Identificado**: 
- Sempre retorna True, mesmo quando produto não existe
- **Impacto**: Feedback incorreto sobre sucesso da operação

#### Método: `calcular_total(self)`
**Comportamento Esperado**: 
- Calcula soma de (preço × quantidade) para todos os itens

**🐛 Bug Proposital Identificado**: 
- Não considera quantidade dos produtos (soma apenas preços)
- **Impacto**: Total incorreto quando quantidade > 1

#### Método: `aplicar_cupom(self, percentual)`
**Comportamento Esperado**: 
- Aceita percentuais entre 0 e 100
- Rejeita valores inválidos (< 0 ou > 100)

**🐛 Bug Proposital Identificado**: 
- Não valida adequadamente percentuais inválidos (aceita valores > 100)
- **Impacto**: Permite descontos impossíveis

#### Método: `total_com_desconto(self)`
**Comportamento Esperado**: 
- Calcula total - (total × percentual/100)

**🐛 Bug Proposital Identificado**: 
- Subtrai valor absoluto em vez de percentual (total - desconto)
- **Impacto**: Cálculo de desconto completamente incorreto

#### Método: `esvaziar_carrinho(self)`
**Comportamento Esperado**: 
- Define self.itens como lista vazia []

**🐛 Bug Proposital Identificado**: 
- Define self.itens como None em vez de lista vazia
- **Impacto**: Quebra operações subsequentes que esperam lista

## Modelos de Dados

### Estado do Carrinho

```python
class CarrinhoDeCompras:
    # Atributos de instância
    itens: List[Dict[str, Union[str, float, int]]]  # Lista de produtos
    desconto: float                                  # Percentual 0-100
```

### Estrutura do Produto

```python
# Tipo do produto armazenado em itens
Produto = {
    "nome": str,        # Identificador único do produto
    "preco": float,     # Valor unitário >= 0
    "quantidade": int   # Quantidade >= 0 (bug: não validado)
}
```

### Estados Válidos do Sistema

1. **Estado Inicial**: `itens = []`, `desconto = 0`
2. **Estado com Produtos**: `itens = [produto1, produto2, ...]`, `desconto >= 0`
3. **Estado com Desconto**: Qualquer estado + `0 <= desconto <= 100`
4. **Estado Inválido (Bug)**: `itens = None` após esvaziar_carrinho()

## Algoritmos

### Algoritmo de Adição de Produtos

**Comportamento Correto Esperado**:
```python
def adicionar_produto(self, nome, preco, quantidade=1):
    # Validação de preço
    if preco < 0:
        raise ValueError("O preço não pode ser negativo.")
    
    # Validação de quantidade (AUSENTE - Bug proposital)
    if quantidade < 0:
        raise ValueError("A quantidade não pode ser negativa.")
    
    # Criação e adição do produto
    produto = {"nome": nome, "preco": preco, "quantidade": quantidade}
    self.itens.append(produto)
```

**🐛 Implementação com Bug**: Não valida quantidade negativa

### Algoritmo de Remoção de Produtos

**Comportamento Correto Esperado**:
```python
def remover_produto(self, nome):
    for item in self.itens:
        if item["nome"] == nome:
            self.itens.remove(item)
            return True
    return False  # Produto não encontrado
```

**🐛 Implementação com Bug**: Sempre retorna True

### Algoritmo de Cálculo de Total

**Comportamento Correto Esperado**:
```python
def calcular_total(self):
    total = 0
    for item in self.itens:
        total += item["preco"] * item["quantidade"]  # Considera quantidade
    return total
```

**🐛 Implementação com Bug**: Não multiplica por quantidade

### Algoritmo de Aplicação de Cupom

**Comportamento Correto Esperado**:
```python
def aplicar_cupom(self, percentual):
    if percentual < 0 or percentual > 100:
        raise ValueError("Percentual deve estar entre 0 e 100")
    self.desconto = percentual
```

**🐛 Implementação com Bug**: Não valida percentual > 100

### Algoritmo de Total com Desconto

**Comportamento Correto Esperado**:
```python
def total_com_desconto(self):
    total = self.calcular_total()
    return total * (1 - self.desconto / 100)  # Aplica percentual
```

**🐛 Implementação com Bug**: Subtrai valor absoluto (total - desconto)

### Algoritmo de Esvaziamento

**Comportamento Correto Esperado**:
```python
def esvaziar_carrinho(self):
    self.itens = []  # Lista vazia
```

**🐛 Implementação com Bug**: Define como None

## Análise de Bugs Educacionais

### Categorização dos Bugs por Tipo

1. **Bugs de Validação**:
   - Quantidade negativa não validada
   - Percentual > 100 aceito indevidamente

2. **Bugs de Lógica de Negócio**:
   - Cálculo de total ignora quantidade
   - Desconto calculado incorretamente

3. **Bugs de Valor de Retorno**:
   - remover_produto() sempre retorna True

4. **Bugs de Estado**:
   - esvaziar_carrinho() quebra estrutura de dados

### Impacto Educacional dos Bugs

Cada bug foi escolhido para ensinar conceitos específicos:

- **Validação de Entrada**: Importância de validar todos os parâmetros
- **Lógica de Cálculo**: Necessidade de testar cálculos complexos
- **Valores de Retorno**: Verificação de feedback correto das operações
- **Integridade de Estado**: Manutenção da consistência interna
## Propriedades de Correção

*Uma propriedade é uma característica ou comportamento que deve ser verdadeiro em todas as execuções válidas de um sistema - essencialmente, uma declaração formal sobre o que o sistema deve fazer. As propriedades servem como ponte entre especificações legíveis por humanos e garantias de correção verificáveis por máquina.*

### Propriedade 1: Adição de produtos válidos

*Para qualquer* produto com nome não-vazio, preço não-negativo e quantidade não-negativa, adicionar o produto ao carrinho deve resultar no produto sendo armazenado com os dados exatos fornecidos.

**Valida: Requisitos 1.1, 1.3, 1.5, 8.1**

### Propriedade 2: Rejeição de preços negativos

*Para qualquer* produto com preço negativo, tentar adicionar o produto deve gerar uma exceção ValueError.

**Valida: Requisitos 1.2**

### Propriedade 3: Rejeição de quantidades negativas

*Para qualquer* produto com quantidade negativa, tentar adicionar o produto deve gerar uma exceção ValueError.

**Valida: Requisitos 1.4**

### Propriedade 4: Remoção de produtos existentes

*Para qualquer* produto que foi adicionado ao carrinho, remover esse produto deve retornar True e o produto não deve mais estar presente na lista de itens.

**Valida: Requisitos 2.1, 8.4**

### Propriedade 5: Remoção de produtos inexistentes

*Para qualquer* nome de produto que não existe no carrinho, tentar remover esse produto deve retornar False e não alterar o estado do carrinho.

**Valida: Requisitos 2.2**

### Propriedade 6: Cálculo correto do total

*Para qualquer* conjunto de produtos no carrinho, o total calculado deve ser exatamente a soma de (preço × quantidade) de cada produto.

**Valida: Requisitos 3.1, 3.3, 3.4, 8.3**

### Propriedade 7: Aplicação de cupons válidos

*Para qualquer* percentual entre 0 e 100 (inclusive), aplicar o cupom deve armazenar o percentual de desconto no carrinho.

**Valida: Requisitos 4.1**

### Propriedade 8: Rejeição de cupons inválidos

*Para qualquer* percentual menor que 0 ou maior que 100, aplicar o cupom deve ser rejeitado (não alterar o desconto atual).

**Valida: Requisitos 4.2, 4.3**

### Propriedade 9: Cálculo correto do desconto

*Para qualquer* carrinho com produtos e desconto válido aplicado, o total com desconto deve ser igual ao total original multiplicado por (1 - percentual/100).

**Valida: Requisitos 4.4, 4.5**

### Propriedade 10: Esvaziamento completo

*Para qualquer* estado do carrinho, após esvaziar, o carrinho deve ter lista de itens vazia, total zero, e deve aceitar novas adições normalmente.

**Valida: Requisitos 5.1, 5.2, 5.3, 5.4**

### Propriedade 11: Produtos duplicados como itens separados

*Para qualquer* nome de produto, adicionar múltiplos produtos com o mesmo nome deve resultar em entradas separadas na lista de itens.

**Valida: Requisitos 8.2**

### Propriedade 12: Invariante de consistência de estado

*Para qualquer* sequência de operações válidas, o carrinho deve manter sua estrutura interna consistente (lista de itens válida, desconto no intervalo correto).

**Valida: Requisitos 2.3, 6.3, 7.1, 7.3, 7.4**
## Tratamento de Erros

### Estratégia de Validação

O sistema deve implementar validação em múltiplas camadas:

1. **Validação de Entrada**: Verificar tipos e valores dos parâmetros
2. **Validação de Estado**: Garantir que operações são válidas no estado atual
3. **Validação de Integridade**: Manter consistência dos dados internos

### Exceções Definidas

#### ValueError para Dados Inválidos
- **Preço negativo**: `ValueError("O preço não pode ser negativo.")`
- **Quantidade negativa**: `ValueError("A quantidade não pode ser negativa.")` (Bug: não implementado)
- **Percentual inválido**: `ValueError("Percentual deve estar entre 0 e 100")` (Bug: não implementado)

### Comportamentos de Erro Esperados vs. Bugs

| Operação | Comportamento Esperado | Bug Implementado | Impacto Educacional |
|----------|----------------------|------------------|-------------------|
| `adicionar_produto(quantidade=-1)` | Lança ValueError | Aceita valor inválido | Ensina validação de entrada |
| `remover_produto("inexistente")` | Retorna False | Retorna True | Ensina verificação de retorno |
| `aplicar_cupom(150)` | Rejeita cupom | Aceita valor inválido | Ensina validação de regras de negócio |
| `esvaziar_carrinho()` seguido de operação | Funciona normalmente | Quebra com AttributeError | Ensina integridade de estado |

### Recuperação de Erros

O sistema deve ser resiliente a erros:
- Operações inválidas não devem corromper o estado
- Exceções devem fornecer mensagens claras
- Estado deve permanecer consistente após erros

## Estratégia de Testes Educacional

### Abordagem Simplificada de Testes

O projeto utiliza uma estratégia educacional focada em simplicidade e clareza:

#### Testes Unitários com Dados Fixos
- **Foco**: Exemplos específicos, casos extremos e condições de erro
- **Objetivo**: Verificar comportamentos concretos e cenários conhecidos
- **Exemplos**:
  - Carrinho vazio tem total zero
  - Adicionar produto específico funciona
  - Casos extremos como quantidade zero

#### Testes com Dados Variados Simples
- **Foco**: Usar conjuntos de dados pré-definidos para maior cobertura
- **Objetivo**: Verificar comportamento com diferentes entradas sem complexidade
- **Abordagem**: Geradores Python nativos e dados fixos
- **Benefício**: Fácil compreensão e manutenção pelos estudantes

### Configuração Simplificada de Testes

Cada teste deve:
- Usar dados fixos ou gerados por funções Python simples
- Focar em cenários específicos que detectem os bugs propositais
- Ser facilmente compreensível por estudantes iniciantes
- Usar apenas Pytest como framework principal

### Geração de Dados de Teste

#### Dados Fixos para Cenários Conhecidos
```python
# Produtos de teste que devem detectar bugs específicos
PRODUTOS_TESTE = [
    ("Notebook", 2500.00, 1),      # Caso normal
    ("Mouse", 50.00, 2),           # Quantidade > 1 (detecta bug do total)
    ("Teclado", 150.00, -1),       # Quantidade negativa (detecta bug de validação)
]

CUPONS_TESTE = [
    ("DESC10", 10),     # Cupom válido
    ("DESC150", 150),   # Cupom inválido > 100% (detecta bug)
]
```

#### Gerador Simples para Variação
```python
import random

def gerar_produto_teste():
    nomes = ["Produto A", "Produto B", "Produto C"]
    return (
        random.choice(nomes),
        round(random.uniform(10.0, 1000.0), 2),
        random.randint(1, 5)
    )
```

### Cobertura de Testes por Bug

| Bug Identificado | Tipo de Teste Recomendado | Estratégia de Detecção |
|------------------|---------------------------|----------------------|
| Quantidade negativa aceita | Teste unitário com dados fixos | Tentar adicionar produto com quantidade -1 |
| `remover_produto()` sempre True | Teste unitário | Tentar remover produto inexistente |
| Total ignora quantidade | Teste com dados fixos | Adicionar produto com quantidade > 1 |
| Cupom > 100% aceito | Teste unitário | Aplicar cupom com 150% |
| Desconto como valor absoluto | Teste com cálculo esperado | Comparar resultado com fórmula correta |
| `esvaziar_carrinho()` define None | Teste unitário | Verificar tipo após esvaziamento |

### Framework de Testes Simplificado

**Pytest apenas**:
- Pytest para estrutura de testes e assertions
- Funções Python nativas para geração de dados variados
- Dados fixos para cenários específicos de detecção de bugs
- Foco na simplicidade e compreensão educacional

### Exemplo de Configuração de Teste

```python
import pytest

def test_adicionar_produto_valido():
    """Testa adição de produto com dados válidos"""
    carrinho = CarrinhoDeCompras()
    carrinho.adicionar_produto("Notebook", 2500.00, 1)
    
    assert len(carrinho.itens) == 1
    assert carrinho.itens[0]["nome"] == "Notebook"
    assert carrinho.itens[0]["preco"] == 2500.00
    assert carrinho.itens[0]["quantidade"] == 1

def test_detectar_bug_quantidade_negativa():
    """Testa se bug de quantidade negativa é detectado"""
    carrinho = CarrinhoDeCompras()
    
    # Este teste deve falhar devido ao bug proposital
    with pytest.raises(ValueError):
        carrinho.adicionar_produto("Produto", 100.0, -1)
```

### Métricas de Sucesso

Os testes devem identificar todos os 6 bugs propositais:
1. ✅ Validação de quantidade negativa ausente
2. ✅ Retorno incorreto em `remover_produto()`
3. ✅ Cálculo de total sem considerar quantidade
4. ✅ Validação de cupom inadequada
5. ✅ Cálculo de desconto incorreto
6. ✅ Estado inválido após `esvaziar_carrinho()`

### Benefícios Educacionais

Esta estratégia de testes ensina:
- **Pensamento Crítico**: Analisar comportamento esperado vs. real
- **Cobertura Sistemática**: Usar propriedades para cobertura abrangente
- **Detecção de Defeitos**: Identificar falhas através de testes automatizados
- **Validação de Regras de Negócio**: Verificar lógica de domínio
- **Manutenção de Qualidade**: Prevenir regressões através de testes contínuos

---

## Conclusão

Este design técnico especifica um sistema educacional que combina funcionalidade real de carrinho de compras com bugs propositais cuidadosamente selecionados. A implementação deve seguir exatamente os bugs documentados para maximizar o valor educacional, permitindo que estudantes pratiquem técnicas profissionais de teste de software em um ambiente controlado e seguro.