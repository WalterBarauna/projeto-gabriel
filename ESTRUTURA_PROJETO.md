# Estrutura do Projeto CarrinhoDeCompras

## Configuração Concluída ✅

### Ambiente Virtual
- ✅ Ambiente virtual `.venv` configurado e ativo
- ✅ Python 3.12.9 configurado

### Dependências Instaladas
- ✅ pytest 9.0.2 - Framework de testes
- ✅ hypothesis 6.151.9 - Testes baseados em propriedades  
- ✅ pytest-cov 7.0.0 - Cobertura de código

### Estrutura de Diretórios
```
projeto/
├── .venv/                          # Ambiente virtual Python
├── src/
│   ├── __init__.py
│   └── carrinho_compras/
│       ├── __init__.py
│       └── README.md
├── tests/
│   ├── __init__.py
│   ├── conftest.py                 # Configuração Hypothesis (100 iterações)
│   └── test_carrinho_compras/
│       └── __init__.py
├── pytest.ini                     # Configuração pytest
├── requirements.txt               # Dependências do projeto
└── ESTRUTURA_PROJETO.md          # Este arquivo
```

### Configurações
- ✅ pytest.ini configurado com markers e cobertura
- ✅ conftest.py configurado para 100 iterações mínimas nos testes de propriedade
- ✅ Estrutura modular preparada para implementação

### Próximos Passos
A tarefa 1 está **CONCLUÍDA**. O projeto está pronto para:
- Implementação da classe CarrinhoDeCompras (Tarefa 2)
- Criação dos testes unitários e de propriedade
- Implementação dos bugs propositais conforme especificação

### Como Ativar o Ambiente
```powershell
.venv\Scripts\Activate.ps1
```

### Como Executar Testes
```powershell
pytest                    # Todos os testes
pytest -v                # Modo verboso
pytest --cov=src         # Com cobertura
```