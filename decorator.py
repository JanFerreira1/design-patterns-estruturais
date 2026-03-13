class Cafe:

    def descricao(self):
        pass

    def preco(self):
        pass


class CafeSimples(Cafe):

    def descricao(self):
        return "Café simples"

    def preco(self):
        return 5.0


class CafeDecorator(Cafe):

    def __init__(self, cafe):
        self.cafe = cafe


class Leite(CafeDecorator):

    def descricao(self):
        return self.cafe.descricao() + " + leite"

    def preco(self):
        return self.cafe.preco() + 2.0


cafe = CafeSimples()
cafe = Leite(cafe)

print(cafe.descricao())
print("Preço:", cafe.preco())