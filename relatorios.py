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
