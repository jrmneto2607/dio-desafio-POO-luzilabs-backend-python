from .conta import Conta
from .saque import Saque

class ContaCorrente(Conta):
    def __init__(self, numero, cliente, limite=500, limite_saques=3):
        super().__init__(numero=numero, cliente=cliente)
        self.__limite = limite
        self.__limite_saques = limite_saques
    def sacar(self, valor):
        numero_saques = len([transacao for transacao in self.historico.transacoes if transacao["tipo"] == Saque.__name__])
        excedeu_limite_saques = numero_saques >= self.__limite_saques
        excedeu_limite = valor > self.__limite
        if excedeu_limite_saques:
            print("Atenção!!! Número máximo de saques excedido.")
        
        elif excedeu_limite:
            print("Atenção!!! Valor de saque excede o limite.")
        
        else:
            return super().sacar(valor)
        
        return False
    
    def __str__(self):
        return f"""\
            Agência:\t{self.agencia}
            C/C:\t\t{self.numero}
            Titular:\t{self.cliente.nome}
        """