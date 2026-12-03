def tela_inicial():
    print("""
===== SISTEMA DE DOAÇÕES DO HEMOCENTRO ===== 
1. Cadastrar doação
2. Listar doações
3. Consultar estatísticas
4. Sair
""")

def cadastrar_doador():
    while True:
        while True:
            try:
                idade = int(input("Digite a idade do doador: "))
                if 16 <= idade <= 69:
                    break
                else:
                    print("Idade inválida! A idade deve ser entre 16 e 69 para ser um doador.")
            except ValueError:
                print("Digite uma opção válida!")
        

        print("""
Grupo sanguíneo:
1. A
2. B
3. AB
4. O""")
        while True:
            try:
                gs = int(input("Escolha: "))
                if gs not in [1, 2, 3, 4]:
                    print("Digite uma opção válida! ")
                

                else:
                    if gs == 1:
                        gs = "A"
                    elif gs == 2:
                        gs = "B"
                    elif gs == 3:
                        gs = "AB"
                    elif gs == 4:
                        gs = "O"
                break  
            except ValueError:
                print("Digite uma opção válida!")



        with open("doacoes.txt", "a") as doacoes:
            doacoes.write(f"{idade};{gs} \n")
        break
    return

def listar():
    try:
        count = 1
        with open("doacoes.txt", "r") as doacoes:
            print("===== DOAÇÕES CADASTRADAS =====")
            for linha in doacoes:
                linha = linha.strip()
                if linha != "":
                    idade, gs = linha.split(";")
                    print(f"Doador {count} - Idade: {idade} anos - Grupo sanguíneo: {gs}")
                    count += 1
    except FileNotFoundError:
        print("""
Nenhuma doação cadastrada.""")

def estatisticas():
    try:
        gsvelho = gsnovo = None
        menoridade = 1000
        count = cA = cB = cAB = cO = maioridade = 0
        with open("doacoes.txt", "r") as doacoes:
                    for linha in doacoes: 
                        linha = linha.strip()
                        if linha != "":
                            idade, gs = linha.split(";")
                            idade = int(idade)

                            if gs == "A":
                                cA += 1
                            elif gs == "B":
                                cB += 1
                            elif gs == "AB":
                                cAB += 1
                            elif gs == "O":
                                cO += 1               
                            count += 1

                            if idade > maioridade:
                                maioridade = idade
                                gsvelho = gs

                            if idade < menoridade:
                                menoridade = idade
                                gsnovo = gs
    
        print(f"""
Total de doações: {count}
A: {cA}
B: {cB}
AB: {cAB}
O: {cO}
Doador mais velho:
Idade: {maioridade} anos
Grupo sanguíneo: {gsvelho}
Doador mais novo:
Idade: {menoridade} anos
Grupo sanguíneo: {gsnovo}
""")

    except FileNotFoundError:
        print("Nenhuma doação cadastrada.")


#INICIO DO SISTEMA

while True:
    try:
        tela_inicial()
        opt = int(input("Escolha uma opção: "))

        while True:
            if opt in [1, 2, 3, 4]:
                if opt == 1:
                    sair = 0
                    while True:
                        if sair == 1:
                            break
                        cadastrar_doador()
                        while True:
                            try:
                                continuar = int(input("""
Deseja cadastrar outro doador?
1. Sim
2. Não
Selecione: """))

                                if continuar == 1:
                                    sair = 0
                                    break
                                elif continuar == 2: 
                                    sair = 1
                                    break
                                else:
                                    print("Digite uma opção válida!") 


                            except ValueError:
                                print("Digite uma opção válida!")
                                sair = 1


                    break
                    
                            
                    
                elif opt == 2:
                    
                    listar()
                    input("Pressione Enter para voltar ao menu...")
                    break

                elif opt == 3:
                    print("""===== ESTATÍSTICAS =====
                    """)
                    estatisticas()
                                       
                    input("Pressione Enter para voltar ao menu...")
                    break

                elif opt == 4:
                    break
            
            else: 
                print("Opção inválida!")
                input("Pressione Enter para voltar ao menu...")
                break

    except ValueError:
        print("Opção inválida!")
        input("Pressione Enter para voltar ao menu...")


