# Configuração global para testes do CarrinhoDeCompras
from hypothesis import settings

# Configuração para testes de propriedade - mínimo 100 iterações
settings.register_profile("carrinho_compras", max_examples=100, deadline=None)
settings.load_profile("carrinho_compras")