def missao_alphara7():
    # Passo 1: Início
    print("--- Exploradora Estelar: Missão Alphara-7 ---")
    print("Aterrissagem concluída. Trajes espaciais prontos.")
    
    conquistas = 0
    explorando = True

    while explorando:
        # Passo 2: Condição de Exploração
        print("\n--- Explorando a superfície ---")
        obstaculo = input("Encontrou uma montanha no caminho? (s/n): ")
        
        if obstaculo == "s":
            # Passo 3: Superar Obstáculo
            passo3 = True
            while passo3:
                escolha = input("Deseja (1) Escalar ou (2) Contornar? ")
                
                if escolha == "1":
                    # Passo 4: Escalada
                    sucesso = input("A escalada teve sucesso? (s/n): ")
                    if sucesso == "s":
                        print("Montanha superada via escalada!")
                        passo3 = False # Sai do passo 3 e continua
                    else:
                        print("Falha na escalada. Tente novamente.")
                        # Continua no loop do passo 3
                else:
                    # Passo 5: Contornar
                    print("A equipe contornou a montanha com sucesso.")
                    passo3 = False # Sai do passo 3 e continua

        # Passo 6: Condição Científica
        achou_algo = input("Encontrou área rica em minerais ou sinais de vida? (s/n): ")
        
        if achou_algo == "s":
            # Passo 7: Coleta de Dados
            print("Coletando dados valiosos...")
            conquistas = conquistas + 1
            
            # Passo 8: Decisão de Continuar ou Retornar
            decisao = input("Deseja (1) Continuar explorando ou (2) Retornar à nave? ")
            if decisao == "2":
                explorando = False # Vai para o passo 9
            # Se escolher 1, o loop volta automaticamente para o passo 2
        else:
            print("Nada encontrado. Retornando à exploração base...")
            # Retorna ao passo 2 automaticamente pelo loop

    # Passo 9: Fim da Exploração
    print("\n--- Missão Encerrada ---")
    print("Retornando à Exploradora Estelar.")
    print("Total de conquistas científicas:", conquistas)
    print("Partindo de volta para a Terra!")

# Chamada da função para iniciar o programa
missao_alphara7()