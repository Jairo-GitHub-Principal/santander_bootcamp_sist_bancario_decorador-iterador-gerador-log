from conta import Conta
from saque import Saque
class ContaCorrente(Conta):
    def __init__(self, cliente,numero_conta, limite=500, limite_saques=3):
        super().__init__(numero_conta, cliente)
        self.limite = limite
        self.limite_saques = limite_saques
    def sacar(self, valor):
        numero_saques = len(
            [transacao for transacao in self.historico.transacoes if transacao["tipo"] == Saque.__name__]
        )
        excedeu_limite = valor > self.limite
        excedeu_saques = numero_saques >= self.limite_saques
        if excedeu_limite:
            print("\n@@@ Operação falhou! O valor do saque excede o limite. @@@")
        elif excedeu_saques:
            print("\n@@@ Operação falhou! Número máximo de saques excedido. @@@")
        else:
            return super().sacar(valor)
        return False
    
    def __str__(self):
        return   f"\nnumero da Conta:{self.numero}\ntitular da Conta:{self.cliente.nome}\nLimite: {self.limite}\nLimite de Saques: {self.limite_saques}\n"

    def __repr__(self):
        return f"<{self.__class__.__name__}:('{self._agencia}','{self._numero}','{self._cliente.nome}')>"    