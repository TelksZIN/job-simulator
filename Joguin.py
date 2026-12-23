dinheiro = 0
saude = 100
fome = 0
itens = []
equipamentos = []
veiculos = []

print("Bem vindo a Job simulator")
print("\n regras: ")
print("1 - Você tem saude, se chegar a 0 é fim de jogo")
print("2 - Você sente fome sempre que trabalha, se chegar a 100 voce perde 10 de saude a cada rodada")
print("3 - Seu objetivo é comprar o BMH F3 na Loja Mundial")
print("\n Boa sorte")

while True:
    fome = max(0, min(100, fome))
    saude = min(100, saude)

    if fome >= 100:
        saude -= 10
        print("Você está morrendo de fome! Perdeu 10 de saúde")

    if saude <= 0:
        print("Sua saúde acabou. Fim de jogo!")
        break

    if "BMH F3" in veiculos:
        print("Você comprou o BMH F3 e venceu o Job simulator!")
        break

    print("\n 1 - trabalhar")
    print("2 - Loja")
    print("3 - Restaurante")
    print("4 - Status")
    print("5 - Sair")

    escolha = input("Digite uma opção valida: ")

    if escolha == "1":
        print("Seja bem vindo a vaga de empregos")
        while True:
            print("1 - compras e revendas")
            print("2 - Segurança")
            print("3 - Professor")
            print("4 - Virtualmente")
            print("5 - Sair")

            trabalho = input("Digite uma opção valida: ")

            if trabalho == "1":
                print("\n Seja bem-vindo a loja de compras e revendas")
                print("1 - Iphone 14 - 2 mil reais")
                print("2 - Notebook Velho - 500 reais")
                print("3 - Fiat Uno 1978 - 6 mil reais")
                print("4 - Revender itens")
                print("5 - Voltar")

                selecao = input("Digite uma opção valida: ")

                if selecao == "1":
                    if dinheiro >= 2000:
                        dinheiro -= 2000
                        itens.append({"nome": "Iphone 14", "preco": 2000})
                        print("Você comprou o iphone")
                    else:
                        print("Você não tem dinheiro suficiente")

                elif selecao == "2":
                    if dinheiro >= 500:
                        dinheiro -= 500
                        itens.append({"nome": "Notebook Velho", "preco": 500})
                        print("Você comprou um Notebook Velho")
                    else:
                        print("Você não tem dinheiro suficiente")

                elif selecao == "3":
                    if dinheiro >= 6000:
                        dinheiro -= 6000
                        itens.append({"nome": "Fiat Uno 1978", "preco": 6000})
                        print("Você comprou um Fiat Uno do ano de 1978")
                    else:
                        print("Você não tem dinheiro suficiente")

                elif selecao == "4":
                    if len(itens) == 0:
                        print("Você não tem itens para revender")
                    else:
                        print("Seus itens disponíveis para revenda:")

                        for numero, item in enumerate(itens, start=1):
                            valor_venda = item["preco"] * 120 // 100
                            print(numero, "-", item["nome"], "- vende por", valor_venda, "reais")

                        opcao = input("Número do item que quer vender (0 para cancelar): ")

                        if opcao.isdigit() and 1 <= int(opcao) <= len(itens):
                            vendido = itens.pop(int(opcao) - 1)
                            valor_venda = vendido["preco"] * 120 // 100
                            dinheiro += valor_venda
                            fome += 5
                            print("Você vendeu", vendido["nome"], "por", valor_venda, "reais")
                            print("Seu dinheiro agora:", dinheiro)
                        elif opcao != "0":
                            print("Item inválido")

                elif selecao == "5":
                    print("Você saiu da loja de compras e revendas")
                    break

                else:
                    print("Digite uma opção correta")

            elif trabalho == "2":
                print("Você trabalhou de segurança e ganhou 700 reais")
                saude -= 2
                fome += 10
                dinheiro += 700
                print(dinheiro)

            elif trabalho == "3":
                print("Você trabalhou de Professor e ganhou 1700 reais")
                saude -= 2
                fome += 10
                dinheiro += 1700
                print(dinheiro)

            elif trabalho == "4":
                print("Bem-vindo ao trabalho online")
                print("1 - Divulgação")
                print("2 - Design")

                online = input("Digite uma opção valida: ")

                if online == "1":
                    print("Você escolheu divulgação")
                    
                    if "Sanguisuga F21" in equipamentos:
                        print("Você fez uma divulgação e ganhou 900 reais")
                        fome += 5
                        dinheiro += 900  
                        print("Seu dinheiro agora:", dinheiro)
                    else:
                        print("Você precisa de um Sanguisuga F21. Compre na Loja Mundial")

                elif online == "2":
                    print("Você escolheu Design")

                    if "Notebook Basico" in equipamentos:
                        print("Você trabalhou como design e ganhou 900 reais")
                        fome += 5
                        dinheiro += 900
                        print("Seu saldo atual: ", dinheiro)
                    else:
                        print("Você precisa de um Notebook Basico para este trabalho")

                else:
                    print("Digite uma opção correta")

            elif trabalho == "5":
                print("Você saiu da sessão de empregos")
                break

            else:
                print("Digite uma opção correta")

    elif escolha == "2":
        print("Seja bem-vindo a Loja Mundial")

        while True:
            print("\n 1 - Sessão Tecnologica")
            print("2 - Sessão de Automoveis")
            print("3 - Sair da loja")

            loja = input("Digite uma opção valida: ")

            if loja == "1":
                print("Seja bem-vindo a sessão tecnologica")

                while True:
                    print("\n Seu dinheiro:", dinheiro)
                    print("1 - Notebook Basico - 1700 reais")
                    print("2 - Sanguisuga F21 - 1200 reais")
                    print("3 - Voltar")

                    compra = input("Digite uma opção valida: ")

                    if compra == "1":
                        if "Notebook Basico" in equipamentos:
                            print("Você já tem esse notebook")
                        elif dinheiro >= 1700:
                            dinheiro -= 1700
                            equipamentos.append("Notebook Basico")
                            print("Você comprou o Notebook Basico")
                        else:
                            print("Você não tem dinheiro suficiente")

                    elif compra == "2":
                        if "Sanguisuga F21" in equipamentos:
                            print("Você já tem esse equipamento")
                        elif dinheiro >= 1200:
                            dinheiro -= 1200
                            equipamentos.append("Sanguisuga F21")
                            print("Você comprou o Sanguisuga F21")
                        else:
                            print("Você não tem dinheiro suficiente")

                    elif compra == "3":
                        break

                    else:
                        print("Digite uma opção correta")

            elif loja == "2":
                print("Seja bem-vindo a sessão de automoveis")

                while True:
                    print("\n Seu dinheiro:", dinheiro)
                    print("1 - KJ6 - 36000 reais")
                    print("2 - BMH F3 - 150000 reais")
                    print("3 - Voltar")

                    compra = input("Digite uma opção valida: ")

                    if compra == "1":
                        if "KJ6" in veiculos:
                            print("Você já tem essa moto")
                        elif dinheiro >= 36000:
                            dinheiro -= 36000
                            veiculos.append("KJ6")
                            print("Você comprou a moto")
                        else:
                            print("Você não tem dinheiro suficiente")

                    elif compra == "2":
                        if "BMH F3" in veiculos:
                            print("Você já tem esse carro")
                        elif dinheiro >= 150000:
                            dinheiro -= 150000
                            veiculos.append("BMH F3")
                            print("Você comprou o carro")
                        else:
                            print("Você não tem dinheiro suficiente")

                    elif compra == "3":
                        break

                    else:
                        print("Digite uma opção correta")

            elif loja == "3":
                print("Até mais")
                break

            else:
                print("Digite uma opção correta")

    elif escolha == "3":
        print("\n Bem-vindo ao restaurante popular")

        while True:
            print("1 - Arroz e feijão - 15 reais")
            print("2 - Hamburguer e refrigerante - 45 reais")
            print("3 - Batata frita e refrigerante - 25 reais")
            print("4 - Sair")

            comida = input("Digite uma opção valida: ")

            if comida == "1":
                print("Você escolheu arroz e feijão")
                if dinheiro >= 15:
                    print("Você comeu arroz e feijão")
                    dinheiro -= 15
                    saude += 5
                    fome -= 10
                else:
                    print("Você não tem dinheiro suficiente")

            elif comida == "2":
                print("Você escolheu Hamburguer e refrigerante")
                if dinheiro >= 45:
                    print("Voce comeu hamburguer e bebeu o refrigerante, porem perdeu -5 de saude")
                    saude -= 5
                    dinheiro -= 45
                    fome -= 25
                else:
                    print("Você não tem dinheiro suficiente")

            elif comida == "3":
                print("Você escolheu Batata frita e refrigerante")
                if dinheiro >= 25:
                    print("Você comeu a batata frita e bebeu o refrigerante, porem perdeu -3 de saude")
                    saude -= 3
                    fome -= 15
                    dinheiro -= 25
                else:
                    print("Você não tem dinheiro suficiente")

            elif comida == "4":
                print("Até Mais")
                break

            else:
                print("Digite uma opção correta")

    elif escolha == "4":
        print("\n ----- STATUS -----")
        print("Dinheiro:", dinheiro)
        print("Saúde:", saude)
        print("Fome:", fome)

        if len(itens) == 0:
            print("Itens para revenda: nenhum")
        else:
            print("Itens para revenda:")
            for item in itens:
                print(" -", item["nome"])

        print("Equipamentos:", equipamentos)
        print("Veículos:", veiculos)

    elif escolha == "5":
        print("Até mais")
        break

    else:
        print("Digite uma opção valida")