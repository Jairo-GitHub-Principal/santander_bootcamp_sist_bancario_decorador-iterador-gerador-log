from abc import ABC, abstractmethod
class Transacao(ABC): # classe abstrata, ABC = Abstract Base Class, 
    # obs: esse ABC significa que a classe Transacao está herdando de uma classe base abstrata (Abstract Base Class) do módulo abc do Python.
    # Uma classe que herda de ABC não pode ser instanciada diretamente se tiver métodos abstratos.
    # Essa classe serve como modelo para outras classes, forçando as subclasses a implementarem métodos obrigatórios definidos com o decorador @abstractmethod.
    
    @property 
    @abstractmethod
    def valor(self): # pelo fato de ser 
        pass

    @classmethod    
    @abstractmethod
    def registrar(cls, conta):
        pass


    # OBS: @property:
    # O @property é um decorador que transforma um método em uma propriedade de leitura.
    # Na prática, você pode chamar o método como se fosse um atributo, sem usar parênteses ().
    # Encapsular o acesso a um atributo.
    # Permitir que no futuro você altere a lógica de leitura sem mudar como o código é chamado.
    # Criar atributos somente leitura (a menos que crie também um @nome.setter).
    # exemplo de chamada desse metodo: uma class que o herda pode chama-lo assim: transacao.valor
    # depositar = Deposito(50)
    # print(depositar.valor)


    # OBS: @abstractmethod
    # O @abstractmethod é um decorador do módulo abc que marca um método como abstrato.
    # Isso significa que toda classe filha é obrigada a implementá-lo.
    # Se a classe filha não implementar, não pode ser instanciada.

    # OBS:
    # @classmethod
    # O @classmethod é um decorador do Python que transforma uma função em método de classe.
    # Isso significa que:    
    # Ele recebe a classe como primeiro parâmetro (cls) em vez da instância (self). 
    # Pode acessar e modificar atributos e métodos da classe. 
    # Pode ser chamado diretamente pela classe, sem precisar criar um objeto.

    # OBS: combinação de classmethod e abstractmethod
    # Quando usamos @classmethod junto com @abstractmethod, estamos criando um método de classe obrigatório em uma classe abstrata.
    # Isso significa que:
    # O método ainda recebe cls como primeiro parâmetro.
    # Ele deve ser implementado por todas as subclasses concretas.
    # Enquanto não for implementado, a subclasse não poderá ser instanciada.