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


