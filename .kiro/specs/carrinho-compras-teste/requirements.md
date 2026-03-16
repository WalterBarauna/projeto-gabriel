# Documento de Requisitos - Sistema CarrinhoDeCompras

## Introdução

Este documento especifica os requisitos para um módulo de carrinho de compras de e-commerce desenvolvido para fins educacionais no contexto do curso Técnico em Informática - UC-13 Teste de Software do Senac. O sistema será implementado com falhas propositais para permitir que estudantes pratiquem técnicas de teste automatizado usando Pytest.

## Glossário

- **CarrinhoDeCompras**: Classe principal que gerencia itens de compra em um sistema de e-commerce
- **Produto**: Item que pode ser adicionado ao carrinho, contendo nome, preço e quantidade
- **Cupom**: Código de desconto que pode ser aplicado ao total da compra
- **Pytest**: Framework de teste automatizado para Python
- **Testador**: Profissional responsável por validar o comportamento do sistema

## Requisitos

### Requisito 1: Gerenciamento de Produtos no Carrinho

**User Story:** Como um usuário de e-commerce, eu quero adicionar produtos ao meu carrinho de compras, para que eu possa acumular itens antes de finalizar a compra.

#### Critérios de Aceitação

1. QUANDO um produto com nome, preço positivo e quantidade válida é fornecido, O CarrinhoDeCompras DEVE adicionar o produto à lista de itens
2. QUANDO um produto com preço negativo é fornecido, O CarrinhoDeCompras DEVE gerar uma exceção ValueError
3. QUANDO um produto com quantidade zero é fornecido, O CarrinhoDeCompras DEVE adicionar o produto com quantidade zero
4. QUANDO um produto com quantidade negativa é fornecida, O CarrinhoDeCompras DEVE gerar uma exceção ValueError
5. O CarrinhoDeCompras DEVE armazenar cada produto com nome, preço e quantidade especificados

### Requisito 2: Remoção de Produtos

**User Story:** Como um usuário de e-commerce, eu quero remover produtos do meu carrinho, para que eu possa ajustar minha seleção antes da compra.

#### Critérios de Aceitação

1. QUANDO um produto existente no carrinho é especificado para remoção, O CarrinhoDeCompras DEVE remover o produto e retornar True
2. QUANDO um produto inexistente no carrinho é especificado para remoção, O CarrinhoDeCompras DEVE retornar False
3. APÓS a remoção de um produto, O CarrinhoDeCompras DEVE manter a integridade da lista de itens restantes

### Requisito 3: Cálculo do Total da Compra

**User Story:** Como um usuário de e-commerce, eu quero visualizar o total da minha compra, para que eu possa saber quanto vou pagar.

#### Critérios de Aceitação

1. QUANDO o carrinho contém um ou mais produtos, O CarrinhoDeCompras DEVE calcular o total multiplicando preço por quantidade de cada item
2. QUANDO o carrinho está vazio, O CarrinhoDeCompras DEVE retornar zero como total
3. O CarrinhoDeCompras DEVE considerar a quantidade de cada produto no cálculo do total
4. PARA TODOS os produtos válidos no carrinho, o total DEVE ser a soma de (preço × quantidade) de cada item

### Requisito 4: Sistema de Cupons de Desconto

**User Story:** Como um usuário de e-commerce, eu quero aplicar cupons de desconto, para que eu possa obter reduções no valor total da compra.

#### Critérios de Aceitação

1. QUANDO um cupom com percentual entre 0 e 100 é aplicado, O CarrinhoDeCompras DEVE armazenar o percentual de desconto
2. QUANDO um cupom com percentual negativo é aplicado, O CarrinhoDeCompras DEVE rejeitar o cupom
3. QUANDO um cupom com percentual acima de 100 é aplicado, O CarrinhoDeCompras DEVE rejeitar o cupom
4. O CarrinhoDeCompras DEVE calcular o total com desconto subtraindo o percentual do total original
5. QUANDO nenhum cupom foi aplicado, o total com desconto DEVE ser igual ao total sem desconto

### Requisito 5: Esvaziamento do Carrinho

**User Story:** Como um usuário de e-commerce, eu quero esvaziar completamente meu carrinho, para que eu possa começar uma nova seleção de produtos.

#### Critérios de Aceitação

1. QUANDO o esvaziamento é solicitado, O CarrinhoDeCompras DEVE remover todos os itens da lista
2. APÓS o esvaziamento, O CarrinhoDeCompras DEVE permitir a adição de novos produtos normalmente
3. APÓS o esvaziamento, o total do carrinho DEVE ser zero
4. O CarrinhoDeCompras DEVE manter sua estrutura interna consistente após o esvaziamento

### Requisito 6: Inicialização do Sistema

**User Story:** Como um desenvolvedor, eu quero que o carrinho seja inicializado corretamente, para que o sistema comece em um estado válido.

#### Critérios de Aceitação

1. QUANDO uma nova instância de CarrinhoDeCompras é criada, O CarrinhoDeCompras DEVE inicializar com uma lista vazia de itens
2. QUANDO uma nova instância é criada, O CarrinhoDeCompras DEVE inicializar com desconto zero
3. O CarrinhoDeCompras DEVE estar pronto para receber operações imediatamente após a inicialização

### Requisito 7: Validação de Dados de Entrada

**User Story:** Como um testador de software, eu quero que o sistema valide adequadamente os dados de entrada, para que comportamentos inesperados sejam evitados.

#### Critérios de Aceitação

1. QUANDO dados inválidos são fornecidos para qualquer operação, O CarrinhoDeCompras DEVE gerar exceções apropriadas
2. O CarrinhoDeCompras DEVE validar tipos de dados antes de processar operações
3. QUANDO operações são realizadas em sequência, O CarrinhoDeCompras DEVE manter consistência de estado
4. O CarrinhoDeCompras DEVE preservar a integridade dos dados após cada operação

### Requisito 8: Comportamento de Múltiplos Produtos

**User Story:** Como um usuário de e-commerce, eu quero gerenciar múltiplos produtos diferentes no carrinho, para que eu possa fazer compras variadas.

#### Critérios de Aceitação

1. QUANDO múltiplos produtos diferentes são adicionados, O CarrinhoDeCompras DEVE armazenar cada produto separadamente
2. QUANDO produtos com o mesmo nome são adicionados, O CarrinhoDeCompras DEVE tratá-los como itens separados
3. O CarrinhoDeCompras DEVE calcular corretamente o total considerando todos os produtos e suas quantidades
4. QUANDO um produto específico é removido de um carrinho com múltiplos itens, O CarrinhoDeCompras DEVE remover apenas o produto especificado