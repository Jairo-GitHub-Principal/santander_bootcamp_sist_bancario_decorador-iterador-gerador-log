from cliente import Cliente
class PessoaFisica(Cliente):
    def __init__(self,nome,data_nasc,cpf,endereco):
        super().__init__(endereco)
        self.nome = nome
        self.data_nasc = data_nasc
        self.cpf = cpf


    def __str__(self):
        return f"\n nome: {self.nome}\n data de nascimento: {self.data_nasc}\n cpf: {self.cpf}\n endereço: {self.endereco}"    
    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}:('{self.nome}','{self.cpf}')>"