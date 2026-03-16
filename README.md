# Sistema CarrinhoDeCompras - Projeto Educacional

## Descrição

Este é um projeto educacional desenvolvido para o curso Técnico em Informática - UC-13 Teste de Software do Senac. O sistema implementa um carrinho de compras básico com **bugs propositais** para que estudantes pratiquem técnicas de teste automatizado.

## Objetivo Educacional

O projeto foi projetado para ensinar:
- Técnicas de teste automatizado com Pytest
- Testes baseados em propriedades com Hypothesis
- Identificação de defeitos através de testes sistemáticos
- Validação de regras de negócio

## Estrutura do Projeto

```
carrinho-compras-teste/
├── src/                    # Código fonte
│   ├── __init__.py
│   └── carrinho.py        # Classe principal (será criada)
├── tests/                 # Testes automatizados
│   ├── __init__.py
│   └── test_carrinho.py   # Testes unitários e de propriedade
├── requirements.txt       # Dependências do projeto
├── pytest.ini           # Configuração do Pytest
├── setup.py             # Configuração do pacote
└── README.md           # Este arquivo
```

## Configuração do Ambiente

### Pré-requisitos
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Instalação

1. Clone ou baixe o projeto
2. Ative o ambiente virtual (se disponível):
   ```bash
   # No Windows
   .venv\Scripts\activate
   
   # No Linux/Mac
   source .venv/bin/activate
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## Executando os Testes

```bash
# Executar todos os testes
pytest

# Executar com cobertura de código
pytest --cov=src --cov-report=html

# Executar apenas testes unitários
pytest -m unit

# Executar apenas testes de propriedade
pytest -m property
```

## Bugs Propositais Implementados

Este projeto contém 6 bugs propositais documentados:

1. **Validação de quantidade**: Não valida quantidades negativas
2. **Retorno de remoção**: Sempre retorna True mesmo quando produto não existe
3. **Cálculo de total**: Não considera a quantidade dos produtos
4. **Validação de cupom**: Aceita percentuais acima de 100%
5. **Cálculo de desconto**: Aplica desconto como valor absoluto em vez de percentual
6. **Esvaziamento**: Define lista como None em vez de lista vazia

## Funcionalidades

- ✅ Adicionar produtos ao carrinho
- ✅ Remover produtos do carrinho
- ✅ Calcular total da compra
- ✅ Aplicar cupons de desconto
- ✅ Calcular total com desconto
- ✅ Esvaziar carrinho completamente

## Tecnologias Utilizadas

- **Python 3.8+**: Linguagem de programação
- **Pytest**: Framework de testes
- **Hypothesis**: Biblioteca para testes baseados em propriedades
- **pytest-cov**: Plugin para cobertura de código

## Contribuição

Este é um projeto educacional. Os bugs são propositais e não devem ser corrigidos - eles fazem parte do exercício de aprendizado.

## Licença

Projeto educacional desenvolvido para fins acadêmicos.