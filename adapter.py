class Pagamento:
    def pagar(self):
        pass


class PagamentoAntigo:
    def realizar_pagamento(self):
        print("Pagamento realizado pelo sistema antigo.")


class PagamentoAdapter(Pagamento):

    def __init__(self, pagamento_antigo):
        self.pagamento_antigo = pagamento_antigo

    def pagar(self):
        self.pagamento_antigo.realizar_pagamento()


pagamento_antigo = PagamentoAntigo()
pagamento = PagamentoAdapter(pagamento_antigo)

pagamento.pagar()