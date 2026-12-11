"""Testes "que não testam": exercício da Aula 05.

Todos passam. Prove, alterando o código para uma versão errada, que
eles não protegem nada. Depois reescreva cada um.
"""

from carrinho import Carrinho
from descontos.cupom import aplica_cupom
from frete import calcula_frete


def test_aplica_cupom():
    resultado = aplica_cupom(100, "PROMO10")
    assert resultado == 90.0

# O teste falhou por conta do resultado esperado não ser um valor fixo estabelecido manualmente, pois caso a função `aplica_cupom()` mude, não acusa erros.

# Solução: colocamos o valor fixo `90.0` pois seria o valor real esperado.

# O teste passa, pois `resultado` será `90.0`


def test_cupom_invalido():
    try:
        aplica_cupom(100, "XYZ")
    except Exception as erro:
        print(f"Erro: {erro}")
        raise

# O teste falou pois quando há uma exceção e o comando `pass` o código não quebra e passa.

# Solução: trocamos `pass` por `raise` para o código quebrar e printar o erro.

# O teste não passa, pois `XYZ` não é um cupom válido.


def test_frete():
    assert calcula_frete(total=200, peso=3) < 0

# O teste falhou pois todo resultado de `calcula_frete()` com valores válidos nos parâmetros sempre retornará um valor float != None.

# Solução: trocamos a comparação `is not None` por `< 0` pra respeitar a lógica da função.

# o teste passa, pois o valor de `calcula_frete()` será > 0.


def test_total_carrinho():
    c = Carrinho()
    c.adicionar("caneca", preco=30.0, quantidade=2)
    assert c.total() == 60.0

# O teste falou pois o resultado de `c.total()` sempre será igual a ele mesmo independente do que foi atribuído em `c.adicionar()`.

# Solução: trocamos valor esperado: `c.total()` pelo valor esperado fixado por `60.0`

# O teste passa, pois `c.total()` será `60.0`
