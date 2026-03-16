# Plano de Implementação: CarrinhoDeCompras

## Visão Geral

Este plano implementa o sistema educacional CarrinhoDeCompras com bugs propositais para ensino de teste de software. O projeto será desenvolvido em Python usando Pytest + Hypothesis para testes automatizados.

**Objetivo Educacional**: Implementar exatamente os 6 bugs documentados para que estudantes pratiquem identificação de defeitos através de testes automatizados simples e diretos.

## Tarefas

- [x] 1. Configurar estrutura do projeto e dependências
  - Criar estrutura de diretórios do projeto
  - Configurar ambiente virtual Python
  - Instalar Pytest e Hypothesis
  - _Requisitos: 6.1, 6.2_

- [-] 2. Implementar classe CarrinhoDeCompras com bugs propositais
  - [x] 2.1 Implementar inicialização e método adicionar_produto
    - Criar classe com __init__ correto
    - Implementar adicionar_produto com validação de preço
    - **BUG PROPOSITAL**: Não validar quantidade negativa
    - _Requisitos: 1.1, 1.2, 1.3, 1.5, 6.1, 6.2_
  
  - [ ]* 2.2 Escrever teste de propriedade para adição de produtos
    - **Propriedade 1: Adição de produtos válidos**
    - **Valida: Requisitos 1.1, 1.3, 1.5, 8.1**
  
  - [ ]* 2.3 Escrever teste de propriedade para rejeição de quantidades negativas
    - **Propriedade 3: Rejeição de quantidades negativas**
    - **Valida: Requisitos 1.4**

- [x] 3. Implementar métodos de remoção e cálculo
  - [x] 3.1 Implementar método remover_produto
    - **BUG PROPOSITAL**: Sempre retornar True
    - _Requisitos: 2.1, 2.2, 2.3_
  
  - [x] 3.2 Implementar método calcular_total
    - **BUG PROPOSITAL**: Não considerar quantidade dos produtos
    - _Requisitos: 3.1, 3.2, 3.3, 3.4_
  
  - [ ]* 3.3 Escrever teste de propriedade para remoção de produtos
    - **Propriedade 4: Remoção de produtos existentes**
    - **Propriedade 5: Remoção de produtos inexistentes**
    - **Valida: Requisitos 2.1, 2.2, 8.4**
  
  - [ ]* 3.4 Escrever teste de propriedade para cálculo de total
    - **Propriedade 6: Cálculo correto do total**
    - **Valida: Requisitos 3.1, 3.3, 3.4, 8.3**

- [ ] 4. Checkpoint - Verificar implementação básica
  - Garantir que todos os testes passem, perguntar ao usuário se há dúvidas.

- [x] 5. Implementar sistema de cupons com bugs
  - [x] 5.1 Implementar método aplicar_cupom
    - **BUG PROPOSITAL**: Não validar percentuais > 100
    - _Requisitos: 4.1, 4.2, 4.3_
  
  - [x] 5.2 Implementar método total_com_desconto
    - **BUG PROPOSITAL**: Subtrair valor absoluto em vez de percentual
    - _Requisitos: 4.4, 4.5_
  
  - [ ]* 5.3 Escrever teste de propriedade para aplicação de cupons
    - **Propriedade 7: Aplicação de cupons válidos**
    - **Propriedade 8: Rejeição de cupons inválidos**
    - **Valida: Requisitos 4.1, 4.2, 4.3**
  
  - [ ]* 5.4 Escrever teste de propriedade para cálculo de desconto
    - **Propriedade 9: Cálculo correto do desconto**
    - **Valida: Requisitos 4.4, 4.5**

- [x] 6. Implementar método de esvaziamento com bug
  - [x] 6.1 Implementar método esvaziar_carrinho
    - **BUG PROPOSITAL**: Definir itens como None em vez de lista vazia
    - _Requisitos: 5.1, 5.2, 5.3, 5.4_
  
  - [ ]* 6.2 Escrever teste de propriedade para esvaziamento
    - **Propriedade 10: Esvaziamento completo**
    - **Valida: Requisitos 5.1, 5.2, 5.3, 5.4**

- [ ] 7. Criar suíte completa de testes unitários
  - [x] 7.1 Implementar testes unitários básicos fornecidos
    - Criar arquivo test_carrinho.py com testes iniciais
    - Implementar todos os testes do projeto.md
    - _Requisitos: 7.1, 7.2, 7.3, 7.4_
  
  - [ ]* 7.2 Expandir testes unitários com cenários adicionais
    - Testar quantidade zero
    - Testar múltiplos produtos
    - Testar comportamento após esvaziamento
    - _Requisitos: 8.1, 8.2, 8.3, 8.4_
  
  - [ ]* 7.3 Escrever testes de propriedade para produtos duplicados
    - **Propriedade 11: Produtos duplicados como itens separados**
    - **Valida: Requisitos 8.2**
  
  - [ ]* 7.4 Escrever teste de propriedade para consistência de estado
    - **Propriedade 12: Invariante de consistência de estado**
    - **Valida: Requisitos 2.3, 6.3, 7.1, 7.3, 7.4**

- [ ] 8. Configurar dados de teste e validação
  - [ ] 8.1 Criar gerador simples de dados de teste
    - Implementar funções para gerar produtos de teste
    - Criar conjuntos de dados fixos para cenários conhecidos
    - Configurar dados para detectar os 6 bugs propositais
    - _Requisitos: 7.1, 7.2_
  
  - [ ]* 8.2 Validar que todos os 6 bugs são detectados pelos testes
    - Executar suíte completa de testes
    - Verificar que cada bug proposital é identificado
    - Documentar quais testes detectam cada bug

- [ ] 9. Checkpoint final - Validação educacional
  - Garantir que todos os testes passem, verificar que os 6 bugs são detectáveis, perguntar ao usuário se há dúvidas.

## Notas Importantes

- Tarefas marcadas com `*` são opcionais e focam em testes
- Cada tarefa referencia requisitos específicos para rastreabilidade
- Os bugs propositais DEVEM ser implementados exatamente como documentado
- Testes de propriedade usam mínimo 100 iterações para robustez
- Checkpoints garantem validação incremental do progresso
- O objetivo é educacional: ensinar identificação de defeitos através de testes

## Bugs Propositais a Implementar

1. **Bug 1**: `adicionar_produto()` não valida quantidade negativa
2. **Bug 2**: `remover_produto()` sempre retorna True
3. **Bug 3**: `calcular_total()` não considera quantidade dos produtos
4. **Bug 4**: `aplicar_cupom()` não valida percentuais > 100
5. **Bug 5**: `total_com_desconto()` subtrai valor absoluto em vez de percentual
6. **Bug 6**: `esvaziar_carrinho()` define itens como None

## Estratégia de Testes

- **Testes Unitários**: Exemplos específicos e casos extremos
- **Dados de Teste**: Conjuntos fixos e geradores simples para variação
- **Cobertura**: Cada bug deve ser detectável por pelo menos um teste
- **Framework**: Pytest apenas, sem dependências complexas
- **Foco**: Simplicidade educacional e facilidade de compreensão