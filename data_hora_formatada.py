from datetime import datetime

class Data_hora_formatada:
    # o inicializador se não receber um valor de entrada na criação da instancia ele seta os valores pdrão 
    def __init__(self, data_hora = datetime.now(),/,*, mascara = "%d/%m/%Y %H:%M:%S"): # padrão da hora de entrada é datetime.now, e padrão da mascara de formatação da data e hora é  fromato pt br "%d/%m/%Y %H:%M:%S"
        self.data_hora_ptbr = data_hora 
        self.mascara= mascara
        self.mascara_en = "%Y-%m-%d %H:%M:%S"
        
   

    def data_hora_atual_ptbr(self):
     
        
        data_hora_formatada = self.data_hora_ptbr.strftime(self.mascara) # strf = string format, strp = string parse pega a hora atual, no formato original que equivale a mascara_en
        return data_hora_formatada



#teste
# data_hora = Data_hora_formatada()
# d_h_f = data_hora.data_hora_atual_ptbr()
# print(d_h_f)