# CarrinhoDeCompras - Sistema Educacional

## Descrição

Este é um projeto educacional desenvolvido para o curso Técnico em Informática - UC-13 Teste de Software do Senac. O sistema implementa um carrinho de compras básico com **bugs propositais** para que estudantes pratiquem identificação de defeitos através de testes automatizados.

## Estrutura do Projeto

```
src/carrinho_compras/
├── __init__.py
├── carrinho.py          # Classe principal (será criada)
└── README.md

tests/test_carrinho_compras/
├── __init__.py
├── test_carrinho.py     # Testes unitários (será criado)
└── test_properties.py   # Testes de propriedade (será criado)
```

## Dependências

- Python 3.12+
- pytest >= 7.0.0
- hypothesis >= 6.0.0
- pytest-cov >= 4.0.0

## Como Executar os Testes

```bash
# Ativar ambiente virtual
.venv\Scripts\Activate.ps1

# Executar todos os testes
pytest

# Executar apenas testes unitários
pytest -m unit

# Executar apenas testes de propriedade
pytest -m property

# Executar com cobertura
pytest --cov=src --cov-report=html
```

## Bugs Propositais Implementados

Este sistema contém 6 bugs propositais para fins educacionais:

1. **Validação de quantidade**: Não valida quantidades negativas
2. **Retorno de remoção**: Sempre retorna True mesmo quando produto não existe
3. **Cálculo de total**: Não considera quantidade dos produtos
4. **Validação de cupom**: Aceita percentuais acima de 100%
5. **Cálculo de desconto**: Subtrai valor absoluto em vez de percentual
6. **Esvaziamento**: Define lista como None em vez de lista vazia

## Objetivo Educacional

Os estudantes devem:
1. Escrever testes que identifiquem cada bug
2. Compreender a diferença entre comportamento esperado e implementado
3. Praticar testes unitários e testes baseados em propriedades
4. Desenvolver pensamento crítico sobre qualidade de software