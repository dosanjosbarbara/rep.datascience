# variaveis
conquistas = 0 
explorando = True
print ('VOce chegou em Alphara 7 e está aqui para explorar')

#inicio do while(enquanto(explorando))
while explorando:
    #questiona oque foi encontrado
    encontrado = input("Voces encontraram algum obstaculo no caminho? Responda apenas com (*sim/nao*)")

    if encontrado == "sim":
        print("\n Vocês encontraram uma enorme montanha bloqueando o caminho.")
        conquistas += 1
        explorando = False

    elif encontrado == "nao":
        print("\n Vocês não encontraram obstáculos e continuaram explorando.")
        explorando = False

    else:
        print("\n Resposta inválida. Por favor, responda com (*sim/nao*)")
        
    
    print(encontrado)

    #continuar = input("\n Deseja continuar explorando? (*sim/nao*): ")
    #if continuar == "sim":
    #   explorando = False