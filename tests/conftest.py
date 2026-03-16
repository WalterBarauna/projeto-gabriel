# Configuração global para testes do CarrinhoDeCompras
import sys
import os
from hypothesis import settings

# Adicionar o diretório raiz ao path para importar src
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# Configuração para testes de propriedade - mínimo 100 iterações
settings.register_profile("carrinho_compras", max_examples=100, deadline=None)
settings.load_profile("carrinho_compras")