class Cliente:
    def __init__(self,endereco):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self,conta,transacao): 
     
       quantidade_transacoes_dia = len(conta.historico.transacoes_do_dia(tipo_transacao = transacao.__class__.__name__)) # call method cls historico
       print("CLS CLIENTE methodo realizar_transacao quantidade_transacoes_dia",quantidade_transacoes_dia)
       if quantidade_transacoes_dia > 2:
           print("Limite diario de transacoes atingido")
           return
       else:
            transacao.registrar(conta)
       
    def adicionar_conta(self,conta):
        self.contas.append(conta) 