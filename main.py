import json

def seguranca(nome_do_arquivo, lista, debug_lista=False):
    try:
        with open(f"{nome_do_arquivo}.json", "r", encoding="utf-8") as file:
            try:
                lista = list(json.load(file))
            except json.decoder.JSONDecodeError: # Tentei reforçar ainda mais a segurança de erros
                with open(f"{nome_do_arquivo}.json", "w", encoding="utf-8") as file:
                    json.dump([], file, ensure_ascii=False, indent=4)
    except FileNotFoundError:
        with open(f"{nome_do_arquivo}.json", "x", encoding="utf-8") as file:
            json.dump([], file, ensure_ascii=False, indent=4)
    except Exception as error:
        print(f"Algum erro ocorreu: {type(error).__name__}: {error}") # coisa nova que aprendi, foi só uma ideia mas eu tive que pesquisar pra saber se era possível

    if debug_lista: # para testes
        print(lista)

    return lista


def criar_conta(lista):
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

        if lista == []:
            numero = 0
        else:
            numero = len(lista)

        conta["numero"] = numero
        conta["nome"] = nome
        conta["saldo"] = saldo

        lista.append(conta)

        with open("contas.json", "w", encoding="utf-8") as file:
            json.dump(lista, file, ensure_ascii=False, indent=4)
        print("Conta registrada com sucesso!")


def depositar(lista):
    while True:
        conta_encontrada = False

        deposito = input(
            "Diga o número da conta para depositar uma quantia [N para voltar]: "
        )

        if deposito.upper() == "N":
            break

        try:
            deposito = int(deposito)
        except ValueError:
            print("Escolha um número")
            continue

        for conta in lista:
            if deposito == conta["numero"]:
                conta_encontrada = True
                while conta_encontrada:
                    confirmar = input(
                        f"Conta encontrada! Nome: {conta['nome']}, deseja depositar? [S/N]: "
                    )[0].strip()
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
                    break
        if not conta_encontrada:
            print("Conta não encontrada")

        with open("contas.json", "w", encoding="utf-8") as file:
            json.dump(lista, file, ensure_ascii=True, indent=4)


def sacar(lista):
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

        for conta in lista:
            if conta["numero"] == qual_sacar:
                saque_encontrado = True
                while True:
                    resp = input(
                        f"Conta encontrada: {conta['nome']}, deseja sacar? [S/N]: "
                    ).strip()[0]
                    if resp.upper() == "S":
                        if (
                            int(conta["saldo"]) == 0
                        ):  # caso a conta não tenha nenhum valor para sacar
                            print("Essa conta possui nenhum saldo restante")
                        else:
                            while True:
                                quantia = input("Quanto você quer sacar? ").replace(
                                    "-", ""
                                )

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

                                    with open(
                                        "contas.json", "w", encoding="utf-8"
                                    ) as file:
                                        json.dump(
                                            lista, file, indent=4, ensure_ascii=False
                                        )

                                    print("Saque adquirido com sucesso!")
                                    print(f"{conta['nome']} -{quantia}")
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


def transferir(lista):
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

        for conta_origem in lista:
            if origem == conta_origem["numero"]:
                origem_encontrada = True
                while True:
                    destino_encontrada = False

                    print(f"Conta de origem encontrada: {conta_origem['nome']}")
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
                        print(
                            "Você já escolheu esta conta para ser a transferência de origem!"
                        )
                        continue

                    for conta_destino in lista:
                        if conta_destino["numero"] == destino:
                            destino_encontrada = True
                            print(f"Conta encontrada: {conta_destino['nome']}")
                            concordar = (
                                input("Deseja continuar? [S/N]: ").strip().upper()[0]
                            )
                            if concordar == "S":
                                while True:
                                    valor = input(
                                        f"Valor para ser transferido de {conta_origem['nome']} para {conta_destino['nome']}: "
                                    )

                                    try:
                                        valor = float(valor)
                                    except ValueError:
                                        print("Insira um valor válido")
                                        continue

                                    if valor > conta_origem["saldo"]:
                                        print(
                                            "Valor acima do saldo da conta de origem!"
                                        )
                                    elif valor < 0:
                                        print("Acrescente um valor válido!")
                                    else:
                                        quantia = f"{valor:.2f}".replace(".", ",")

                                        conta_origem["saldo"] -= valor
                                        conta_destino["saldo"] += valor

                                        print(
                                            f"Transferência de R${quantia} bem sucedida!"
                                        )
                                        print(f"{conta_origem['nome']} -{valor}")
                                        print(f"{conta_destino['nome']} +{valor}")

                                        with open(
                                            "contas.json", "w", encoding="utf-8"
                                        ) as file:
                                            json.dump(
                                                lista,
                                                file,
                                                ensure_ascii=False,
                                                indent=4,
                                            )

                                        break
                            elif concordar == "N":
                                break
                            elif concordar not in "SN":
                                print("Escolha inválida")

                    if not destino_encontrada:
                        print("Conta de destino não encontrada")

        if not origem_encontrada:
            print("Conta de origem não encontrada")


def consultar_saldo(lista):
    while True:
        consulta_encontrada = False
        consulta = input("Informe o número da conta: ")

        try:
            consulta = int(consulta)
        except ValueError:
            print("Insira um número válido!")
            continue

        for conta in lista:
            if consulta == conta["numero"]:
                consulta_encontrada = True
                consulta_adquirida = f"{conta['saldo']:.2f}".replace(".", ",")

                print(f"Conta encontrada: {conta['nome']}: R${consulta_adquirida}")
                input()
        if not consulta_encontrada:
            print("Conta não encontrada")
            input()
        break


def listar_contas(lista):
    print("--- Contas disponíveis ------------------------------------------")
    for conta in lista:
        print(f"{conta["nome"]} \tNúmero: {conta["numero"]}")
    input()

