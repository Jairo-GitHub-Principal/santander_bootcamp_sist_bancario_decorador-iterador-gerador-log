from datetime import datetime
from data_hora_formatada import Data_hora_formatada
# from decorador_data_hora import Decorador_data_hora
class Historico:

    @staticmethod
    def data_hora_atual_ptbr():
        data_hora_atual = Data_hora_formatada(mascara= "%d-%m-%Y")
        data_retornada_str = data_hora_atual.data_hora_atual_ptbr() 
        if isinstance(data_retornada_str, tuple):
            data_retornada_str = data_retornada_str[0]
            # print("str _ date",data_retornada_str)
        data_retornada_dt = datetime.strptime(data_retornada_str, "%d-%m-%Y")
        # print("dt_date", data_retornada_dt,type(data_retornada_dt))
        
        return data_retornada_dt
    
    def __init__(self):
        self._transacoes = []
    
    
    @property
    def transacoes(self):
        
        return self._transacoes

   
    def adicionar_transacao(self, transacao):
        
        self._transacoes.append(
            {
                "tipo": transacao.__class__.__name__,
                "valor": transacao.valor,
                "data": datetime.now().strftime("%d-%m-%Y"),
            }
        )

        # print("class Historico metodo adicionar_transacao quantidade de transacoes",len(self._transacoes))

    def gerar_relatorio(self, tipo_transacao = None):
        # print("cls Historico , metodo gerar_relatorio , argumento recebido:" ,tipo_transacao)
        for transacao in self._transacoes:
            if tipo_transacao is None or transacao["tipo"].lower() == tipo_transacao.lower():
                # print("cls Historico metodo gerar_relatorio quantidade de transacoes",len(transacao))    
                yield transacao
       
                # print("csl Historico metodo gerar_relatorio quantidade de transacoes",len(transacao))    
    # se no metodo abaixo for removido o parametdo tipo_transacao, nos lugares onde esta sendo chamado o metdo gerar_relatorio não pode mais ser passado argumentos na chamada do metodo
    def transacoes_do_dia(self, tipo_transacao = None): # filtragem das operações feitas no dia
        data_atual =  Historico.data_hora_atual_ptbr()

        transacoes = []
        for transacao in self._transacoes:
            data_transacao = datetime.strptime(transacao["data"], "%d-%m-%Y")
            # print("CLS Historico methodo transacoes_do_dia (for) data_transacao",data_transacao,"data_atual",data_atual)
            if data_atual == data_transacao:
                transacoes.append(transacao)
                # print("Class Historico metodo transacoes_do_dia (if) quantidade de transacoes",len(transacoes))
                
               

        

        # o codigo acima poderia ter ficado assim:
        # transacoes = [
        # transacao
        # for transacao in self._transacoes
        # if datetime.strptime(transacao["data"], "%d-%m-%Y %H:%M").date() == data_atual.date()
        # ]
        return transacoes
        

# h = Historico()

# h.data_hora_atual_ptbr()