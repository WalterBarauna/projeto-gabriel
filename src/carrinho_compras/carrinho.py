"""
Módulo CarrinhoDeCompras - Sistema educacional para teste de software

Este módulo implementa uma classe CarrinhoDeCompras com bugs propositais
para fins educacionais no ensino de teste de software.

IMPORTANTE: Este código contém bugs intencionais para prática de testes.
"""


class CarrinhoDeCompras:
    """
    Classe que representa um carrinho de compras de e-commerce.
    
    Esta implementação contém bugs propositais para fins educacionais:
    - Bug 1: Não valida quantidade negativa no método adicionar_produto
    - Bug 2: remover_produto sempre retorna True (mesmo quando produto não existe)
    - Bug 3: calcular_total não considera quantidade dos produtos (soma apenas preços)
    - Bug 4: aplicar_cupom não valida percentuais > 100
    - Bug 5: total_com_desconto subtrai valor absoluto em vez de percentual
    - Bug 6: esvaziar_carrinho define itens como None em vez de lista vazia
    
    Atributos:
        itens (list): Lista de produtos no carrinho
        desconto (float): Percentual de desconto aplicado (0-100)
    """
    
    def __init__(self):
        """
        Inicializa o carrinho de compras.
        
        Cria um carrinho vazio com desconto zero.
        """
        self.itens = []
        self.desconto = 0
    
    def adicionar_produto(self, nome, preco, quantidade=1):
        """
        Adiciona um produto ao carrinho de compras.
        
        Args:
            nome (str): Nome do produto
            preco (float): Preço unitário do produto
            quantidade (int): Quantidade do produto (padrão: 1)
            
        Raises:
            ValueError: Se o preço for negativo
            
        Note:
            BUG PROPOSITAL: Não valida se quantidade é negativa
        """
        # Validação de preço (implementação correta)
        if preco < 0:
            raise ValueError("O preço não pode ser negativo.")
        
        # BUG PROPOSITAL: Não validar quantidade negativa
        # A validação abaixo deveria existir mas foi omitida propositalmente:
        # if quantidade < 0:
        #     raise ValueError("A quantidade não pode ser negativa.")
        
        # Criar e adicionar produto ao carrinho
        produto = {
            "nome": nome,
            "preco": preco,
            "quantidade": quantidade
        }
        self.itens.append(produto)
    
    def remover_produto(self, nome):
        """
        Remove um produto do carrinho de compras.
        
        Args:
            nome (str): Nome do produto a ser removido
            
        Returns:
            bool: True se o produto foi removido, False se não foi encontrado
            
        Note:
            BUG PROPOSITAL: Sempre retorna True, mesmo quando produto não existe
        """
        # Procurar e remover o produto (implementação parcialmente correta)
        for item in self.itens:
            if item["nome"] == nome:
                self.itens.remove(item)
                # Deveria retornar True apenas aqui, mas o bug faz retornar sempre True
                break
        
        # BUG PROPOSITAL: Sempre retorna True, mesmo quando produto não existe
        # A implementação correta seria:
        # return True (apenas se produto foi encontrado e removido)
        # return False (se produto não foi encontrado)
        return True
    
    def calcular_total(self):
        """
        Calcula o total dos produtos no carrinho.
        
        Returns:
            float: Total dos produtos no carrinho
            
        Note:
            BUG PROPOSITAL: Não considera quantidade dos produtos (soma apenas preços)
        """
        total = 0
        for item in self.itens:
            # BUG PROPOSITAL: Não multiplica por quantidade
            # A implementação correta seria: total += item["preco"] * item["quantidade"]
            total += item["preco"]  # Soma apenas o preço, ignora quantidade
        
        return total
    
    def aplicar_cupom(self, percentual):
        """
        Aplica um cupom de desconto ao carrinho.
        
        Args:
            percentual (float): Percentual de desconto (deve estar entre 0 e 100)
            
        Raises:
            ValueError: Se o percentual for negativo
            
        Note:
            BUG PROPOSITAL: Não valida percentuais > 100
        """
        # Validação parcial (implementação incompleta)
        if percentual < 0:
            raise ValueError("O percentual de desconto não pode ser negativo.")
        
        # BUG PROPOSITAL: Não validar percentual > 100
        # A validação abaixo deveria existir mas foi omitida propositalmente:
        # if percentual > 100:
        #     raise ValueError("O percentual de desconto não pode ser maior que 100.")
        
        # Aplicar o desconto
        self.desconto = percentual
    
    def total_com_desconto(self):
        """
        Calcula o total do carrinho aplicando o desconto.
        
        Returns:
            float: Total com desconto aplicado
            
        Note:
            BUG PROPOSITAL: Subtrai valor absoluto em vez de percentual
        """
        total = self.calcular_total()
        
        # BUG PROPOSITAL: Subtrai valor absoluto em vez de calcular percentual
        # A implementação correta seria: return total * (1 - self.desconto / 100)
        return total - self.desconto  # Subtrai valor absoluto incorretamente
    
    def esvaziar_carrinho(self):
        """
        Esvazia completamente o carrinho de compras.
        
        Remove todos os itens do carrinho, mantendo o desconto aplicado.
        
        Note:
            BUG PROPOSITAL: Define itens como None em vez de lista vazia
        """
        # BUG PROPOSITAL: Define self.itens como None em vez de lista vazia
        # A implementação correta seria: self.itens = []
        self.itens = None  # Define como None incorretamente