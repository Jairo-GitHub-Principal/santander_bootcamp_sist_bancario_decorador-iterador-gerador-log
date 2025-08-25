from historico import Historico

class Conta:
    def __init__(self,numero,cliente):
        self._saldo = 0.0
        self._numero = numero
        self._agencia = "0001"
        self._cliente = cliente # objeto da classe cliente
        self._historico = Historico()
    
    # o metodo nova_conta ele retorna uma instancia da calsse conta, entendi que esse metodo cria um objeto da classe Conta e retorna esse objeto
    @classmethod # define um metodo como metodo de classe
    def nova_conta(cls,cliente,numero): # um metodo de classe tem o cls como primeiro argumento, ao contrario  do metodo de intancia que tem self como primeiro argumento
        # print("\n=== Nova Conta ===",numero) # tests se o numero chegou aqui
        return cls(cliente,numero)
    
    @property # define um metodo como propriedade podendo ser chamado como um atributo
    def saldo(self):
        return self._saldo
    @property # define um metodo como propriedade podendo ser chamado como um atributo
    def numero(self):
        return self._numero
    @property # define um metodo como propriedade podendo ser chamado como um atributo
    def agencia(self):
        return self._agencia
    @property # define um metodo como propriedade podendo ser chamado como um atributo
    def cliente(self):
        return self._cliente
    @property # define um metodo como propriedade podendo ser chamado como um atributo
    def historico(self):
        return self._historico
        
    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print("\n=== Depósito realizado com sucesso! ===")
        else:
            print("\nOperação falhou! O valor informado é inválido.")
            return False

        return True

    def sacar(self, valor):
        
        saldo = self.saldo  # variavel local para armazenar o saldo, para nao alterar o saldo original
        
        excedeu_saldo = valor > saldo 

        if excedeu_saldo:
            print("\nOperação falhou!  saldo suficiente")
        elif valor > 0:
            self._saldo -= valor
            print("\n Saque realizado com sucesso")
            return True

        else:
            print("\nOperação falhou! O valor informado é inválido.")

        return False   
    
    def str (self):
        return f"\nnumero C/C:{self.numero}\n titular da Conta:\n{self.cliente}\nLimite: {self.limite}\nLimite de Saques: {self.limite_saques}\n"