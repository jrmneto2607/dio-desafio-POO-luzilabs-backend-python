from .historico import Historico

class Conta():
    def __init__(self, numero, cliente):
        self.__saldo = 0
        self.__numero = numero
        self.__agencia = "0001"
        self.__cliente = cliente
        self.__historico = Historico()
    
    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(numero, cliente)
    
    @property
    def saldo(self):
        return self.__saldo 
    @property 
    def numero(self):
        return self.__numero
    @property
    def agencia(self):
        return self.__agencia
    @property
    def cliente(self):
        return self.__cliente
    @property
    def historico(self):
        return self.__historico
    

    def sacar(self, valor):
        saldo = self.saldo
        if valor > saldo:
            print("Atenção!!! Saldo insuficiente para saque.")
        
        elif valor > 0:
            self.__saldo -= valor
            print(f"Saque de R${valor} realizado com sucesso.")
            return True
        else:
            print("Atenção!!! Valor de saque inválido.")
        
        return False
    
    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print(f"Depósito de R${valor} realizado com sucesso.")
            return True
        else:
            print("Atenção!!! Valor de depósito inválido.")
        
        return False
    
    def __str__(self):
        return f"""\
            Agência:\t{self.agencia}
            C/C:\t\t{self.numero}
            Titular:\t{self.cliente.nome}
        """
    
    