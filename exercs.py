from random import randint
import json

def sistema_bancario():
    contas = []

    try:
        with open("contas.json", "r", encoding="utf-8") as file:
            contas = json.load(file)
    except FileNotFoundError:
        with open("contas.json", "x", encoding="utf-8") as file:
            json.dump([], file, indent=4)
    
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
                while True:
                    conta = {}
                    conta.clear()

                    nome = input("Digite o nome da sua conta [N para voltar]: ")

                    if nome.upper() == "N":
                        break

                    while True:
                        saldo = input("Digite o número do seu saldo: ")

                        if "-" in saldo:
                            print("Você não pode acrescentar um saldo negativo")
                            continue

                        try:
                            saldo = float(saldo)
                            break
                        except ValueError:
                            print("Acrescente um número válido")
                    
                    if contas == []:
                        numero = 0
                    else:
                        numero = len(contas)

                    conta["numero"] = numero
                    conta["nome"] = nome
                    conta["saldo"] = saldo

                    contas.append(conta)
                    
                    with open("contas.json", "w", encoding="utf-8") as file:
                        json.dump(contas, file, ensure_ascii=False , indent=4)
                    print("Conta registrada com sucesso!")
            case 2:
                pass
            case 3:
                pass
            case 4:
                pass
            case 5:
                pass
            case 6:
                pass
            case 0:
                pass
            case _:
                pass

    
sistema_bancario()