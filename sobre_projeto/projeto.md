Senac - Técnico em Informática Turma 2024.2.180 Componente Curricular:
UC-13 Teste de Software Data: Manaus, 13 de marćo de 2026

Situação de aprendizagem Você foi contratado como testador de software
júnior em uma empresa de tecnologia que desenvolve sistemas para
e-commerce.​ Seu primeiro desafio é atuar na validação de um módulo
responsável por controlar o comportamento de um carrinho de compras. A
equipe de desenvolvimento implementou a classe principal, mas o líder
técnico informou que o código foi entregue com pressa e pode conter
falhas de regra de negócio.​ Seu papel, como profissional de testes, é: ​

compreender o comportamento esperado da classe; elaborar casos de teste;
executar testes automatizados com Pytest; identificar falhas no
comportamento dos métodos; registrar quais cenários estão falhando e por
quê.

Neste contexto, você não deve apenas "rodar testes".​ Você deve pensar
como um testador de software do mercado: analisar entradas válidas,
inválidas, estados do objeto e efeitos colaterais dos métodos.

Objetivos da atividade Ao final desta atividade, os alunos deverão ser
capazes de: ●​ ●​ ●​ ●​ ●​

compreender o papel do teste automatizado em software orientado a
objetos; criar testes unitários com Pytest; identificar defeitos em
regras de negócio; validar estados internos de objetos após a execução
de métodos; propor melhorias na cobertura de testes.

    Cenário do sistema A classe CarrinhoDeCompras deve representar um
carrinho simples de um e-commerce.​ Ela possui os seguintes
comportamentos esperados: ●​ ●​ ●​ ●​ ●​

adicionar produto ao carrinho; remover produto do carrinho; calcular o
total da compra; aplicar cupom de desconto; esvaziar o carrinho.

Entretanto, o código entregue pela equipe contém falhas propositais.​ Os
alunos deverão descobrir essas falhas por meio de testes.

Estrutura sugerida do projeto projeto/ │ ├── carrinho.py └──
test_carrinho.py

Arquivo carrinho.py Este é o código da classe que será testada.​ Ele
contém erros propositais. class CarrinhoDeCompras: def **init**(self):
self.itens = \[\] self.desconto = 0 def adicionar_produto(self, nome,
preco, quantidade=1): if preco \< 0: raise ValueError("O preço não pode
ser negativo.") produto = { "nome": nome, "preco": preco, "quantidade":
quantidade }

self.itens.append(produto) def remover_produto(self, nome): for item in
self.itens: if item\["nome"\] == nome: self.itens.remove(item) return
True return True def calcular_total(self): total = 0 for item in
self.itens: total += item\["preco"\] return total def
aplicar_cupom(self, percentual): if percentual \< 0 or percentual \>
100: return self.desconto = percentual def total_com_desconto(self):
total = self.calcular_total() return total - self.desconto def
esvaziar_carrinho(self): self.itens = None

Orientações Você deverá criar testes automatizados com Pytest para
verificar se a classe CarrinhoDeCompras funciona corretamente. Seu
trabalho é analisar os métodos e testar cenários como: ●​ ●​ ●​ ●​ ●​ ●​ ●​ ●​ ●​
●​

inserção de produto com dados válidos; inserção com preço inválido;
inserção com quantidade inválida; remoção de produto existente; remoção
de produto inexistente; cálculo do total com um ou mais itens; cálculo
do total considerando quantidade; aplicação de cupom válido e inválido;
total com desconto; esvaziamento do carrinho.

O foco da atividade não é apenas escrever código, mas também pensar
criticamente sobre o comportamento esperado do sistema.

Arquivo test_carrinho.py A seguir está um conjunto inicial de testes.​
Ele já oferece um ponto de partida, mas não cobre tudo.​ Além disso, os
alunos devem expandi-lo com novos cenários. import pytest from carrinho
import CarrinhoDeCompras

def test_carrinho_inicia_vazio(): carrinho = CarrinhoDeCompras() assert
carrinho.itens == \[\]

def test_adicionar_produto_com_dados_validos(): carrinho =
CarrinhoDeCompras() carrinho.adicionar_produto("Mouse", 100.0, 2) assert
len(carrinho.itens) == 1 assert carrinho.itens\[0\]\["nome"\] == "Mouse"
assert carrinho.itens\[0\]\["preco"\] == 100.0 assert
carrinho.itens\[0\]\["quantidade"\] == 2

def test_adicionar_produto_com_preco_negativo(): carrinho =
CarrinhoDeCompras() with pytest.raises(ValueError):
carrinho.adicionar_produto("Teclado", -50.0, 1)

def test_remover_produto_existente(): carrinho = CarrinhoDeCompras()
carrinho.adicionar_produto("Monitor", 800.0, 1) resultado =
carrinho.remover_produto("Monitor") assert resultado is True assert
carrinho.itens == \[\]

def test_remover_produto_inexistente_deve_retornar_false(): carrinho =
CarrinhoDeCompras() carrinho.adicionar_produto("Notebook", 3000.0, 1)
resultado = carrinho.remover_produto("Impressora") assert resultado is
False

def test_calcular_total_com_um_item(): carrinho = CarrinhoDeCompras()
carrinho.adicionar_produto("Cadeira", 500.0, 1) assert
carrinho.calcular_total() == 500.0

def test_calcular_total_considerando_quantidade(): carrinho =
CarrinhoDeCompras() carrinho.adicionar_produto("Pen Drive", 50.0, 3)
assert carrinho.calcular_total() == 150.0

def test_aplicar_cupom_valido(): carrinho = CarrinhoDeCompras()
carrinho.aplicar_cupom(10) assert carrinho.desconto == 10

def test_total_com_desconto_percentual(): carrinho = CarrinhoDeCompras()
carrinho.adicionar_produto("HD Externo", 200.0, 1)
carrinho.aplicar_cupom(10) assert carrinho.total_com_desconto() == 180.0

def test_esvaziar_carrinho(): carrinho = CarrinhoDeCompras()
carrinho.adicionar_produto("Webcam", 250.0, 1)
carrinho.esvaziar_carrinho() assert carrinho.itens == \[\]

Percepção Ao executar os testes, alguns devem passar e outros devem
falhar.​ Essas falhas indicam que existe discrepância entre o
comportamento esperado e a implementação real. Esse é exatamente o tipo
de situação comum no mercado.​ O testador nem sempre recebe um sistema
correto. Muitas vezes, ele precisa: ●​ ●​ ●​ ●​ ●​

interpretar requisitos; projetar testes adequados; encontrar defeitos;
evidenciar o erro com objetividade; colaborar com a equipe de
desenvolvimento.

Desafios Depois de executar os testes iniciais, os alunos devem ampliar
a suíte de testes com novos cenários, como: 1.​ testar se quantidade zero
deve ser aceita ou rejeitada; 2.​ testar se quantidade negativa deve
gerar erro; 3.​ testar o comportamento do carrinho após esvaziar e tentar
adicionar novos itens; 4.​ testar múltiplos produtos no cálculo do total;
5.​ testar cupom com valor acima de 100;

6.​ testar cupom negativo; 7.​ verificar se a estrutura interna do
carrinho continua consistente após várias operações.
