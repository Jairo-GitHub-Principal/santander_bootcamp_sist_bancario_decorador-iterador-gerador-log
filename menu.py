import textwrap
from deposito import Deposito
from saque import Saque
from pessoaFisica import PessoaFisica
from contaCorrente import ContaCorrente
from decorador_data_hora import Decorador_data_hora
class Menu:
  data_hora = Decorador_data_hora() # intanciando o decorador

  def menu():
    menu = """\n
    [d]\tDepositar
    [s]\tSacar  
    [e]\tExtrato
    [nc]\tNova Conta
    [lc]\tListar Contas
    [lu]\tListar Usuarios
    [nu]\tNovo Usuario
    [q]\tSair
    => """
    return input(textwrap.dedent(menu))


  def filtrar_cliente(self,cpf,clientes):
    cliente_filtrado = [cliente for cliente in clientes if cliente.cpf == cpf]
    return cliente_filtrado[0] if cliente_filtrado else None

  def recuperar_conta_cliente(self,cliente):
    # print("recuperando conta do cliente",cliente.cpf)
    # print("conta encontrada:" ,cliente.contas)
   
    if not cliente.contas:
      print("O cliente ainda nao possui contas")
      return None
    # FIXME: não permite cliente escolher a conta
    return cliente.contas[0]
    


 
  @data_hora.decorador_data_hora
  def depositar(self,clientes): # recebe uma lista com todos os clientes cadastrados
    cpf = input("Informe o CPF do cliente: ")
    
    menu_inicial = Menu()
    cliente_encontrado = menu_inicial.filtrar_cliente(cpf,clientes) # retorna um objeto com os dados do cliente
    
    

    if not cliente_encontrado:
      print("Cliente nao encontrado")
      return
    valor = float(input("Informe o valor do deposito: "))
    transacao = Deposito(valor) # instancia de da classe  Deposito
   
    conta = menu_inicial.recuperar_conta_cliente(cliente_encontrado)
    if not conta:
      return
    cliente_encontrado.realizar_transacao(conta,transacao)

  @data_hora.decorador_data_hora
  def sacar(self,clientes):
    cpf = input("Informe o CPF do cliente: ")
    menu_inicial = Menu()
    cliente = menu_inicial.filtrar_cliente(cpf,clientes)

    if not cliente:
      print("Cliente nao encontrado")
      return

    valor = float(input("Informe o valor do saque: "))
    transacao = Saque(valor) # intancia da classe saque

    conta = menu_inicial.recuperar_conta_cliente(cliente)
    if not conta:
      return    

    cliente.realizar_transacao(conta,transacao)

  @data_hora.decorador_data_hora
  def exibir_extrato(self,clientes):
    
    cpf = input("Informe o CPF do cliente: ")
    menu_inicial = Menu()
    cliente = menu_inicial.filtrar_cliente(cpf,clientes)

    if not cliente:
      print("Cliente nao encontrado")
      return

    menu_inicial = Menu()  
    conta = menu_inicial.recuperar_conta_cliente(cliente)
    if not conta:
      return
    
    print("\n==Extrato==")
    print("numero da conta:",conta.cliente.contas[0].numero) # cliente tem uma lista de contas
    print("agencia:",conta.cliente.contas[0].agencia) # cliente tem lista de contas
    print("titular da conta: ", conta.cliente.nome) # conta tem um objeto cliente
    transacoes = conta.historico.transacoes # recupera dados da transação que foi realizada, e armazena na variavel transacao, 
                                            # pra ser adicionado ao extrato
    extrato = ""
    tem_transacao = False # inicia com valor false
    for transacao in conta.historico.gerar_relatorio(): # se aqui for passado o argumento com nome da transação sera filtrado e o extrato so exibira as transações informada pelo argumento, se não forma passado nenhum argumento sera ecibido todoas transações
      tem_transacao = True # se tiver um trasação com o valor passado no filtro, o valor da variavel tem_transacao vai ser true
      extrato += f"\ndata da transacao: {transacao['data']}\n{transacao['tipo']}:\n\tR$ {transacao['valor']:.2f}\n"
    if not transacoes:
      extrato = "Nao foram realizadas movimentacoes."
   
    
    print(extrato)   
    print(f"\nSaldo:\n\tR$ {conta.saldo:.2f}")
    print("=============")

  @data_hora.decorador_data_hora
  def criar_cliente(self,clientes): # clientes = [], tras uma lista com todos clientes que ja foram cadastrados, ou uma lista vazia se nenhum for cadastrado
    # if len(clientes) > 0:
    #   print("clientes recebidos em criar_cliente",clientes[0].nome) # impirminto um nome da pessoa cadastrada para teste
      
    
    cpf = input("Informe o CPF (somente numeros): ")
    
    munu_iniciar = Menu()
    cliente = munu_iniciar.filtrar_cliente(cpf,clientes) # pega a lista de clientes e percorre ela pra ver se cpf informado para cadastrar ja existe na base dedados

    if cliente:
      print("Ja existe um cliente com esse CPF")
      return

    nome = input("Informe o nome completo: ")
    data_nasc = input("Informe a data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informe o endereco (logradouro, nro - bairro - cidade/sigla estado): ")      
    cliente = PessoaFisica(nome=nome,data_nasc=data_nasc,cpf=cpf,endereco=endereco)   
    clientes.append(cliente)   
    # print("Cliente cadastrado com sucesso",clientes[0]) # esse imprime todos os dados da pessoa cadastrada
    print(cliente.__str__() ) # esse imprime todos os dados da pessoa cadastrada

  @data_hora.decorador_data_hora
  def criar_conta(self, numero_conta,clientes,contas): # recebe o numero da conta, a lista de clientes e a lista de contas
    cpf = input("Informe o CPF do cliente: ")

    menu_inicial = Menu()
    cliente = menu_inicial.filtrar_cliente(cpf,clientes)

    # print("Cliente encontrado",clientes[0].__str__()) 
    # if cliente > 0:
    #   print("cliente filtrado",cliente.nome)

    if not cliente:
      print("Cliente nao encontrado")
      return
    
    # abaixo o metodo chamado, nova_conta() é uma metodo de classe obs: Um método de classe recebe automaticamente a classe como primeiro argumento
    # ele recebe um objeto  chamado cliente   e o uma variavel numero_conta, esses dois argumentos, vai ser armazenado nas respectivas propriedades na classe conta
    conta = ContaCorrente.nova_conta(cliente = cliente,numero=numero_conta) # e sera retornado uma instancia da classe conta com o objeto cliente e o numero da conta
    contas.append(conta) # aqui chamamos a lista contas[] e adicionamos o objeto conta nessa lista 
    cliente.contas.append(conta)
    print("\nConta criada com sucesso")
    print(conta)
   

  def listar_contas(self,contas):   
    for conta in contas:
      print("=" * 100)
      print(textwrap.dedent(str(conta)))

  def listar_clientes(self,clientes):
    for cliente in clientes:
      print("=" * 100)
      print(textwrap.dedent(str(cliente)))    
    
  def main(self):
    clientes =[]
    contas = []
    menu_inicial = Menu()
    while True:
      opcao = Menu.menu()
      if opcao == "d": # chama a função depositar
        
        menu_inicial.depositar(clientes)
      
      elif opcao == "s": # chama a função sacar
         menu_inicial.sacar(clientes)

      elif opcao == "e": # chama a função que exibe o extrato
        menu_inicial.exibir_extrato(clientes)

      elif opcao == "nu": # chama a função que cria um novo cliente
        menu_inicial.criar_cliente(clientes)

      elif opcao == "nc": # chama a função que cria uma nova conta
        numero_conta = len(contas) + 1 # incrementa o numero da conta
        #print("teste da lista de cliente cadastrados para criar uma nova conta: \n" ,"nome: ",clientes[0].nome," cpf:" ,clientes[0].cpf)
        #print("numero da conta sera: ",numero_conta)
        
        menu_inicial.criar_conta(numero_conta,clientes,contas) # chama o metodo criar_conta, e passa o numero da conta, a lista de clientes e a lista de contas
      elif opcao == "lc": # chama a função que lista as contas
        menu_inicial.listar_contas(contas)
      elif opcao == "lu": # chama a função que lista os clientes
        menu_inicial.listar_clientes(clientes)          
    
      elif opcao == "q":
        break


menu_inicial = Menu()
menu_inicial.main()