# variaveis
conquistas = 0 
explorando = True

print ('Voce chegou em Alphara 7 e está aqui para explorar')

#inicio do while(enquanto(explorando))
while explorando:
    #questiona oque foi encontrado
    encontrado = input("Voces encontraram algum obstaculo no caminho? Responda apenas com (sim/nao)")

    if encontrado == "sim":
        decisao = input("voces desejam escalar ou contornar a montanha? (escalar/contornar)")

        if decisao == "escalar":
            print("Vocês decidiram escalar a montanha e conseguiram conquistar o topo.")
            conquistas += 1
            
        elif decisao == "contornar":
            print("Vocês decidiram contornar a montanha e encontraram um caminho alternativo.")
        else:
            print("Resposta inválida. Por favor, responda com (escalar/contornar)")   