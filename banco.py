"""
Sistema bancario simple.

Modela una cuenta con depósitos y retiros, y un cliente
que tiene asociada una cuenta bancaria.
"""


class Cuenta:
    def __init__(self, titular, saldoinicial=0):
        self.titular = titular
        self.saldo = saldoinicial

    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Depósito exitoso, nuevo saldo: {self.saldo}")
        else:
            print("Cantidad inválida para el proceso")

    def retirar(self, cantidad):
        if cantidad <= self.saldo:
            self.saldo -= cantidad
            print(f"Transacción exitosa, nuevo saldo: {self.saldo}")
        else:
            print("Saldo insuficiente para realizar el retiro")

    def consultarsaldo(self):
        print(f"Su saldo actual es {self.saldo}")

    def __str__(self):
        return f"Cuenta de {self.titular}, con un saldo de {self.saldo}"


class Cliente:
    def __init__(self, nombre, idcliente):
        self.nombre = nombre
        self.idcliente = idcliente
        self.cuenta = Cuenta(nombre)

    def __str__(self):
        return f"{self.nombre} ID: {self.idcliente}"


if __name__ == "__main__":
    cliente1 = Cliente("Miguel", 12345)
    cliente1.cuenta.consultarsaldo()
    cliente1.cuenta.depositar(100)
    cliente1.cuenta.depositar(300)
    cliente1.cuenta.retirar(50)
    print(cliente1.cuenta)
    print(cliente1)
