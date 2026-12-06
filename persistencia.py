import json
from cadastros import Clientes
from cadastros import Veiculo


def salvar_clientes(cadastros_clientes):
    dados_salvar_clientes={}
    for cpf, dados in cadastros_clientes.items():
       
       dados_cliente=dados["cliente"].__dict__
       id=dados["ID"]

   
       dados_salvar_clientes[cpf]={
        "ID":id,
        "cliente": dados_cliente
         }
    
    with open("dados_salvar_clientes.json", "w") as arquivo:
        json.dump(dados_salvar_clientes,arquivo,ensure_ascii=False, indent=4)

def salvar_veiculos(cadastros_veiculos):
    dados_salvar_veiculos={}
    for placa, dados in cadastros_veiculos.items():
        dados_veiculos=dados.__dict__
        dados_salvar_veiculos[placa]={
            "dados_veiculos":dados_veiculos
        }
    
    with open("dados_salvar_veiculos.json", "w") as arquivo:
        json.dump(dados_salvar_veiculos,arquivo,ensure_ascii=False, indent=4)



def salvar_catalogo(catalago):
    with open("catalogo.json", "w") as arquivo:
        json.dump(catalago, arquivo, ensure_ascii=False, indent=4)

def salvar_solicitacoes_servico(Solicitaçoes_serviço):
    with open("Solicitaçoes_serviço.json", "w") as arquivo:
        json.dump(Solicitaçoes_serviço, arquivo, ensure_ascii=False, indent=4)

def carregar_json_clientes():
    dic_temp={
        
    }
    try:
        with open("dados_salvar_clientes.json", "r") as arquivo:
            clientes=json.load(arquivo)
            for cpf, dados in clientes.items():
               atributos = dados["cliente"]
               id = dados["ID"]
               
               
               cliente = Clientes(
               atributos["nome"],
               atributos["cpf"],
               atributos["telefone"]
                                     )
            
               dic_temp[cpf]={
                "cliente":cliente,
                "ID":id }
            
        
        return dic_temp
    
    except FileNotFoundError:
        return {}


def carregar_json_veiculos():
    
    
    try:
        with open("dados_salvar_veiculos.json", "r") as arquivo:
            dados_veiculos=json.load(arquivo)
            dic_veiculos={}
            for placa, dados in dados_veiculos.items():
                placa=placa
                atributos=dados["dados_veiculos"]
                objeto_veiculos=Veiculo(
                    atributos["placa"],
                    atributos["modelo"],
                    atributos["proprietario"],
                    atributos["cpf_proprietario"]
                    )
                dic_veiculos[placa]=objeto_veiculos    
                
            
            return dic_veiculos
    except FileNotFoundError:
        return {}


def carregar_json_catalogo():
    try:
        with open("catalogo.json", "r") as arquivo:
            catalogo=json.load(arquivo)
            return catalogo
    except FileNotFoundError:
        return []



def carregar_Json_Solicitaçoes_serviço():
    try:
        with open("Solicitaçoes_serviço.json","r") as arquivo:
            solicitaçoes=json.load(arquivo)
            return solicitaçoes
        
    except FileNotFoundError:
        return {}