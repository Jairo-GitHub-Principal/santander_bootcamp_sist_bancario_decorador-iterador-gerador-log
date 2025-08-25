from transacao import Transacao
class Deposito(Transacao): # herda da classe Transacao
    def __init__(self, valor):
        self._valor = valor 

    @property  # subscreve a propriedade valor
    def valor(self):
        return self._valor

    def registrar(self, conta): # subscreve o metodo registrar
        sucesso_transacao = conta.depositar(self.valor)

        if sucesso_transacao:
            conta.historico.adicionar_transacao(self)