import main

def sistema_bancario():
    contas = []

    contas = main.seguranca("contas", contas)

    while True:
        print("""--- Sistema Bancário ---
    1 - Criar conta
    2 - Depositar
    3 - Sacar
    4 - Transferir
    5 - Consultar saldo
    6 - Listar contas
    0 - Sair""")

        escolha = input(">>> ")

        try:
            escolha = int(escolha)
        except ValueError:
            print("Digite apenas números!")
            continue

        match escolha:
            case 1:
                main.criar_conta(contas)
            case 2:
                main.depositar(contas)
            case 3:
                main.sacar(contas)
            case 4:
                main.transferir(contas)
            case 5:
                main.consultar_saldo(contas)
            case 6:
                print(contas)
                main.listar_contas(contas)
                print(contas)
            case 0:
                break
            case _:
                print("Insira uma escolha válida!")
    print("< < Volte sempre ! > >")

if __name__ == "__main__":
    sistema_bancario()