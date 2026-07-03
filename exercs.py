from random import randint
import json

def sistema_bancario():
    contas = []

    try:
        with open("contas.json", "r", encoding="utf-8") as file:
            try:
                contas = list(json.load(file))
            except json.decoder.JSONDecodeError: # Tentei reforçar ainda mais a segurança de erros
                with open("contas.json", "w", encoding="utf-8") as file:
                    json.dump([], file, indent=4)
    except FileNotFoundError:
        with open("contas.json", "x", encoding="utf-8") as file:
            json.dump([], file, indent=4)
    except Exception as error:
        print(f"Algum erro ocorreu: {type(error).__name__}: {error}") # coisa nova que aprendi, foi só uma ideia mas eu tive que pesquisar pra saber se era possível
    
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
                while True:
                    conta_encontrada = False

                    deposito = input("Diga o número da conta para depositar uma quantia [N para voltar]: ")

                    if deposito.upper() == "N":
                        break

                    try:
                        deposito = int(deposito)
                    except ValueError:
                        print("Escolha um número")
                        continue

                    for conta in contas:
                        if deposito == conta["numero"]:
                            conta_encontrada = True
                            while conta_encontrada:
                                confirmar = input(f"Conta encontrada! Nome: {conta["nome"]}, deseja depositar? [S/N]: ")[0].strip()
                                if confirmar.upper() == "S":
                                    while True:
                                        saldo_novo = input("Valor a ser depositado: ")
                                        try:
                                            saldo_novo = float(saldo_novo)
                                        except ValueError:
                                            print("Insira uma quantia válida")
                                            continue

                                        conta["saldo"] += saldo_novo
                                        print("Quantia depositada com sucesso!")
                                        print(f"+{saldo_novo}")
                                        break
                                elif confirmar.upper() == "N":
                                    print("Depósito cancelado")
                                    break
                                elif confirmar.upper() not in "SN":
                                    print("Escolha inválida!")
                                break
                    if not conta_encontrada:
                        print("Conta não encontrada")

                    with open("contas.json", "w", encoding="utf-8") as file:
                        json.dump(contas, file, ensure_ascii=True, indent=4)
            case 3:
                while True:
                    saque_encontrado = False

                    qual_sacar = input("Diga o número da conta que você quer sacar [N para sair]: ")

                    if qual_sacar.upper() == "N":
                        break

                    try:
                        qual_sacar = int(qual_sacar)
                    except ValueError:
                        print("Diga apenas números")
                        continue

                    for conta in contas:
                        if conta["numero"] == qual_sacar:
                            saque_encontrado = True
                            while True:
                                resp = input(f"Conta encontrada: {conta["nome"]}, deseja sacar? [S/N]: ").strip()[0]
                                if resp.upper() == "S":
                                    if int(conta["saldo"]) == 0: # caso a conta não tenha nenhum valor para sacar
                                        print("Essa conta possui nenhum saldo restante")
                                    else:
                                        while True:
                                            quantia = input("Quanto você quer sacar? ").replace("-", "")

                                            try:
                                                quantia = float(quantia)
                                            except ValueError:
                                                print("Insira uma quantia válida!")
                                                continue

                                            saldo = float(conta["saldo"])

                                            if quantia > saldo:
                                                print("Quantia acima do limite!")
                                                continue
                                            else:
                                                saldo -= quantia
                                                conta["saldo"] = saldo

                                                with open("contas.json", "w", encoding="utf-8") as file:
                                                    json.dump(contas, file, indent=4, ensure_ascii=False)

                                                print("Saque adquirido com sucesso!")
                                                print(f"{conta["nome"]} -{quantia}")
                                            break   
                                elif resp.upper() == "N":
                                    print("Saque cancelado")
                                    break
                                elif resp.upper() not in "SN":
                                    print("Escolha 'S' ou 'N'!")
                                    continue
                                break
                    if not saque_encontrado:
                        print("Conta não encontrada")
            case 4:
                while True:
                    origem_encontrada = False
                    origem = input("Número da conta de origem [N para voltar]: ")

                    if origem.strip().upper() == "N":
                        break

                    try:
                        origem = int(origem)
                    except ValueError:
                        print("Insira um número válido")
                        continue
                    
                    for conta_origem in contas:
                        if origem == conta_origem["numero"]:
                            origem_encontrada = True
                            while True:
                                destino_encontrada = False

                                print(f"Conta de origem encontrada: {conta_origem["nome"]}")
                                print("Encontrou a errada? Digite C !")

                                destino = input("Número da conta de destino [C para cancelar]: ")

                                if destino.upper().strip() == "C":
                                    break

                                try:
                                    destino = int(destino)
                                except ValueError:
                                    print("Insira um número válido")
                                    continue

                                if destino == conta_origem["numero"]:
                                    print("Você já escolheu esta conta para ser a transferência de origem!")
                                    continue

                                for conta_destino in contas:
                                    if conta_destino["numero"] == destino:
                                        destino_encontrada = True
                                        print(f"Conta encontrada: {conta_destino["nome"]}")
                                        concordar = input("Deseja continuar? [S/N]: ").strip().upper()[0]
                                        if concordar == "S":
                                            while True:
                                                valor = input(f"Valor para ser transferido de {conta_origem["nome"]} para {conta_destino["nome"]}: ")

                                                try:
                                                    valor = float(valor)
                                                except ValueError:
                                                    print("Insira um valor válido")
                                                    continue

                                                if valor > conta_origem["saldo"]:
                                                    print("Valor acima do saldo da conta de origem!")
                                                elif valor < 0:
                                                    print("Acrescente um valor válido!")
                                                else:
                                                    quantia = f"{valor:.2f}".replace(".", ",")

                                                    conta_origem["saldo"] -= valor
                                                    conta_destino["saldo"] += valor

                                                    print(f"Transferência de R${quantia} bem sucedida!")
                                                    print(f"{conta_origem["nome"]} -{valor}")
                                                    print(f"{conta_destino["nome"]} +{valor}")

                                                    with open("contas.json", "w", encoding="utf-8") as file:
                                                        json.dump(contas, file, ensure_ascii=False, indent=4)

                                                    break
                                        elif concordar == "N":
                                            break
                                        elif concordar not in "SN":
                                            print("Escolha inválida")

                                if not destino_encontrada:
                                    print("Conta de destino não encontrada")

                    if not origem_encontrada:
                        print("Conta de origem não encontrada")

            case 5:
                while True:
                    consulta_encontrada = False
                    consulta = input("Informe o número da conta: ")

                    try:
                        consulta = int(consulta)
                    except ValueError:
                        print("Insira um número válido!")
                        continue
                    
                    for conta in contas:
                        if consulta == conta["numero"]:
                            consulta_encontrada = True
                            consulta_adquirida = f"{conta["saldo"]:.2f}".replace(".", ",")

                            print(f"Conta encontrada: {conta["nome"]}: R${consulta_adquirida}")
                            input()
                    if not consulta_encontrada:
                        print("Conta não encontrada")
                        input()
                    break

            case 6:
                print("--- Contas disponíveis ------------------------------------------")
                for conta in contas:
                    print(f"{conta["nome"]} \tNúmero: {conta["numero"]}")
                input()
            case 0:
                break
            case _:
                print("Insira uma escolha válida!")
    print("< < Volte sempre ! > >")

if __name__ == "__main__":
    sistema_bancario()