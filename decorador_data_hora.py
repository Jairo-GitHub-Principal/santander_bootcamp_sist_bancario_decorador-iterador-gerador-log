import functools
from datetime import datetime
from data_hora_formatada import Data_hora_formatada
from pathlib import Path

class Decorador_data_hora:
    ROOT_PATH = Path(__file__).parent

    # mascara_pt_br = "%d/%m/%Y %H:%M:%S"
    #mascara_en = "%m/%d/%Y %H:%M:%S"
   
    @staticmethod 
    def decorador_data_hora(funcao):
        @functools.wraps(funcao) # atraves do wraps conseguimos  manter as caracteristicas originais da função que sera decorada, como  o nome da função, sem ele a função que foi decorada passaria a ter as caracteristicas da função de envelope, como nome por exemplo
        # a palavra wraps e wrapper significa, respectivamente, envoltorio e envolucro
        def wrapper(*args, **kwargs):
            data_hora = Data_hora_formatada(mascara= "%d-%m-%Y %H:%M") # cria uma instancia de data_hora_formatada
            data_hora_ptbr = data_hora.data_hora_atual_ptbr() # o metodo data_hora_atual_ptbr() retorna a data e hora formatada, com o formato informado na criação da instancia
            resultado = funcao(*args, **kwargs)
            
            with open(Decorador_data_hora.ROOT_PATH / "log.txt","a") as arquivo:
                arquivo.write(
                    f"Data: {data_hora_ptbr} Função: '{funcao.__name__.upper()}' executada com argumentos: {args} e {kwargs}.\n"
                    f"Retornou {resultado}\n"
                )    
            print(f"Função: {funcao.__name__.upper()}" )
            print(f"Data e hora dessa operação: {data_hora_ptbr}" ) 
            return resultado
        return wrapper
    


    @staticmethod # como estamos dentro de uma classe precisamos definir o metodo como statico, pra não precisar usar passar o self como argumento obrigatorio
    @decorador_data_hora
    def ola_mundo():
        print("ola mundo")

    


# dh = Decorador_data_hora()    
# print(dh.ola_mundo())


# obs.: chamada e criação do arquivo de log , com a definição "a"
#   O "a" no open("log.txt", "a") significa append (acrescentar).
#   
#   Detalhes:
#   
#   Se o arquivo não existir, ele será criado.
#   
#   Se o arquivo já existir, o conteúdo não será apagado; os novos dados serão adicionados ao final do arquivo.
#   
#   O cursor de escrita fica sempre no final do arquivo, independentemente de onde você estava antes.