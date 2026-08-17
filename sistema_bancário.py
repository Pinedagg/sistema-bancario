saldo = 0
deposito = 0
saque = 0
menu = 0
voltar = ""


def infomenu():
    global menu

    print()
    print("------------------------------------")
    print("            MENU BANCÁRIO           ")
    print("------------------------------------")
    print(" [1] Consultar Saldo")
    print(" [2] Depositar")
    print(" [3] Sacar")
    print(" [4] Cancelar")
    print("------------------------------------")
    menu = int(input(" R:. "))
    print()


def voltarmenu():
    global voltar

    print()
    print("------------------------------------")
    print("           VOLTAR AO MENU")
    print("------------------------------------")
    print(" [S] Sim")
    print(" [N] Não")
    print("------------------------------------")
    voltar = input(" R:. ")
    print()


def depositar(saldoConta, valor):
    saldoConta = saldoConta + valor
    return saldoConta


def sacar(saldoConta, valor):
    if valor > 0 and valor <= saldoConta:
        saldoConta = saldoConta - valor

        print("------------------------------------")
        print("           SALDO DA CONTA           ")
        print("------------------------------------")
        print()
        print(" Saque feito com sucesso!")
        print(" Valor de saque:", saque, "R$")
        print(" Saldo atual:", saldoConta, "R$")
    else:
        if valor <= 0:
            print("      SAQUE INVÁLIDO!!     ")
            print(" Motivo: Maior do que saldo")

    return saldoConta


saldo = 1000

while True:
    # limpatela
    infomenu()

    if menu == 1:
        # limpatela
        print("------------------------------------")
        print("           SALDO DA CONTA           ")
        print("------------------------------------")
        print()
        print(" Seu saldo atual é de", saldo, "R$")

        voltarmenu()

        if voltar == "N":
            menu = 4

    elif menu == 2:
        # limpatela
        print("------------------------------------")
        print("              DEPÓSITO              ")
        print("------------------------------------")
        print()
        deposito = float(input(" Qual valor do depósito? "))

        print()
        saldo = depositar(saldo, deposito)

        print("------------------------------------")
        print("           SALDO DA CONTA           ")
        print("------------------------------------")
        print()
        print(" Depósito feito com sucesso!")
        print(" Valor de depósito:", deposito, "R$")
        print(" Saldo atual:", saldo, "R$")

        voltarmenu()

        if voltar == "N":
            menu = 4

    elif menu == 3:
        # limpatela
        print("------------------------------------")
        print("          SAQUE DO USUÁRIO          ")
        print("------------------------------------")
        print()
        saque = float(input(" Qual valor do saque? "))

        print()
        saldo = sacar(saldo, saque)

        voltarmenu()

        if voltar == "N":
            menu = 4

    if menu == 4:
        break

print("Obrigado pelo teste")
print("SISTEMA BANCÁRIO by Pineda")