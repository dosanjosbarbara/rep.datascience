conquistas = 0
explorando = True

print("--- Exploradora Estelar: Missão Alphara-7 ---")

while explorando:
    # PASSO 2: Condição de Exploração
    obstaculo = input("\nVocês encontraram um obstáculo (montanha)? (sim/nao): ")
    
    if obstaculo == "sim":
        # PASSO 3: Superar Obstáculo
        decisao = input("Desejam 'escalar' ou 'contornar' a montanha? ")
        
        if decisao == "escalar":
            # PASSO 4: Escalada
            sucesso = input("A escalada teve sucesso? (sim/nao): ")
            if sucesso == "nao":
                print("Falha na escalada! Retornando ao planejamento...")
                continue # REDIRECIONA: Volta ao início do 'while' (Passo 2/3)
            else:
                print("Escalada concluída com sucesso!")
        
        elif decisao == "contornar":
            # PASSO 5: Contornar
            print("Contornando a montanha com segurança...")
    
    # PASSO 6: Condição Científica
    cientifica = input("\Encontraram área rica em minerais ou sinais de vida? (sim/nao): ")
    
    if cientifica == "sim":
        # PASSO 7: Coleta de Dados
        print("Coletando dados valiosos...")
        conquistas += 1 # Soma a conquista aqui!
        
        # PASSO 8: Decisão de Continuar ou Retornar
        escolha = input("Desejam 'continuar' ou 'retornar' à nave? ")
        if escolha == "retornar":
            explorando = False # PASSO 9: Fim da Exploração (Sai do while)
        # Se escolher 'continuar', o código termina o IF e volta ao Passo 2 sozinho
    else:
        print("Área sem sinais de interesse. Continuando busca...")
        # Retorna ao Passo 2 automaticamente pelo laço do while

# PASSO 9: Fim
print("\n" + "="*30)
print(f"MISSÃO FINALIZADA!")
print(f"Total de descobertas incríveis: {conquistas}")
print("A Exploradora Estelar parte de volta para a Terra.")