def faturamento_total_ordens(Solicitaçoes_serviço,catalago):
    total=0
    for status_ordem in Solicitaçoes_serviço.values():
        if status_ordem["status_ordem"]=="finalizada":
           for dados in catalago:
               quantidade=status_ordem["serviço"].count( dados["serviço"])
               total+=dados["preço"]*quantidade

    print(f"Total: R$ {total:.2f}")

def serviço_mais_solicitado(Solicitaçoes_serviço, catalago):
    dict_temp = {}
    

    for dados in catalago:
        dict_temp[dados["serviço"]] = 0

    # Depois: começa a contagem
    for status_ordem in Solicitaçoes_serviço.values():
       if status_ordem["status_ordem"] == "finalizada":
            for dados in catalago:
                quantidade = status_ordem["serviço"].count(dados["serviço"])
                dict_temp[dados["serviço"]] += quantidade
        
    if not any(ordem["status_ordem"] == "finalizada" for ordem in Solicitaçoes_serviço.values()):
        print("Não existe nenhuma ordem finalizada")
        return
            
                
    acumulador=0
    for servico, quantidade in dict_temp.items():
        if quantidade>=acumulador:
            campeao=servico
            acumulador=quantidade
    if acumulador>0:
       print("serviço mais pedido:", campeao)
    else:
        print("ninguem ganhou essa porra")
