

class Clientes():
    def __init__(self,nome,cpf, telefone):
        self.nome=nome
        self.cpf=cpf
        self.telefone=telefone
        

class Veiculo:
    def __init__(self, placa, modelo,proprietario, cpf_proprietario):
        self.placa = placa
        self.modelo = modelo
        self.proprietario = proprietario
        self.cpf_proprietario= cpf_proprietario





def validar_placa():
    """Valida se a placa tem o formato básico correto (ex: 7 caracteres)."""
    while True:
        placa=input("Insira a placa do veículo (ex: ABC1234 ou ABC1D23): ").strip()
        placa = placa.strip().upper()
        if not placa.isalnum():
            print("❌ Erro: A placa deve conter apenas letras e números.")
            continue        
        
        if len(placa) != 7:
            print("❌ Erro: A placa deve ter exatamente 7 caracteres (ex: ABC1234 ou ABC1D23).")
        
        else:
            return placa
            





# --- FUNÇÃO DE CADASTRO (Focada apenas no fluxo) ---


def criar_cliente(cadastros_clientes,id):
    id +=1
    while True:
        nome=input("Digite o nome do cliente: ")
        if not nome.strip():
            print("❌ Erro: O nome não pode ficar vazio.")
            continue
        break
    
    
    while True:
       cpf=input("Digite o CPF do cliente: ")
       cpf = cpf.strip()
       if not validar_cpf(cpf):
           print("❌ Erro: CPF inválido. Tente novamente, seu maldito!")
           continue
           
        
       if cpf in cadastros_clientes:
           print("❌ Erro: CPF já cadastrado. Tente novamente.")
           continue
       break
    
    telefone=input("Digite o telefone do cliente: ")
    telefone = telefone.strip()
    
    cliente= Clientes(nome,cpf,telefone)
    cadastros_clientes[cpf]={
        "ID":id,
        "cliente":cliente
    }
    
    return id
    
    

def criar_veiculo(cadastros_veiculos,cadastros_clientes):
    print("\n--- NOVO CADASTRO DE VEÍCULO ---")
    
    # Validações aplicadas de forma limpa
    while True:
        placa=validar_placa()
        
        if placa in cadastros_veiculos:
            print(f"❌ Erro: Já existe um veículo cadastrado com a placa {placa}.")
        else:
            break
            

    
    modelo = input("Digite o modelo do veículo: ")
    modelo=modelo.strip()
    if not modelo:
        print("❌ Erro: O modelo não pode ficar vazio.")
        return

    
    cpf = input("Digite cpf do proprietário: ").strip()
    cpf = cpf.strip()
    if cpf not in cadastros_clientes:  
       print("❌ Erro: O proprietário não encontrado.")
       return
    else:
        print("✅ Proprietário encontrado, seu maldito!")
    
    cpf_proprietario=cpf
    
    cliente=cadastros_clientes[cpf]["cliente"]
    
    proprietario=cliente.nome
    
    
    
       
    if not proprietario:
        print("❌ Erro: O proprietário não pode ficar vazio.")
        return
    
    


    # Se passou por tudo, cria o objeto
    novo_veiculo = Veiculo(placa=placa, modelo=modelo, proprietario=proprietario,cpf_proprietario=cpf_proprietario)
    cadastros_veiculos[placa] = novo_veiculo
    print(f"✅ Veículo '{modelo}' cadastrado com sucesso!")





def validar_cpf(cpf):
    """Valida se o CPF tem o formato básico correto (ex: 11 dígitos)."""
    if len(cpf) != 11 or not cpf.isdigit():
        print("❌ Erro: O CPF deve ter exatamente 11 dígitos numéricos.")
        return False
    return True


def registro_serviços(catalago):
    serviço=input("Digite o serviço: ")
    serviço=serviço.strip().lower()
        
    if not serviço.strip():
        print("Serviço não pode ficar vazio.")
        return
    try:
        preço=float(input("Digite o preço do serviço: "))
        if preço < 0:
            print("Preço não pode ser negativo.")
            return
    except ValueError:
        print("❌ Erro: O preço deve ser um número válido.")
        return
    
    for dados in catalago:
        if serviço == dados["serviço"]:
            print("Serviço já cadastrado.")
            return
    
    novo_serviço={
        "serviço":serviço,
        "preço":preço
        }
    catalago.append(novo_serviço)    
    
 
def criar_ordem_serviço(id_ordens, Solicitaçoes_serviço, cadastros_veiculos, catalago):
    id_ordens+=1
    
    status_ordem=("aberta")
    
    while True:
        placa=input("insira a placa do veiculo")
        placa=placa.strip().upper()
        if placa not in cadastros_veiculos:
            print("placa nao encontrada")
            continue
        else:
            break
        
    
    Solicitaçoes_serviço[id_ordens]={
                "placa":placa,
                "serviço":[],
                "status_ordem":status_ordem
            }

    while True:
        print("Selecione um serviço: ao finalizar, digite(sair)")
        for numero, dados in enumerate(catalago, start=1):
            print(numero, dados["serviço"], dados["preço"])
    
        resposta = input("Escolha um serviço: ").strip().lower()    
        if resposta=="sair":
            status_ordem=("finalizada")
            Solicitaçoes_serviço[id_ordens]["status_ordem"]=status_ordem
            break 
        else:
            if not resposta.isdigit():
                print("Desgraçado, digite um numero correspondente ao item do catalago")
                continue
        
        resposta = int(resposta)
        
        if resposta >= 1 and resposta <= len(catalago):
          indice = resposta - 1
          Solicitaçoes_serviço[id_ordens]["serviço"].append(catalago[indice]["serviço"])
                           
        else:
            print("Desgraçado, digite um numero correspondente ao item do catalago")
            continue
        
         
    total=0  
    for dic in catalago:
        for dic_serviço in Solicitaçoes_serviço[id_ordens]["serviço"]:
            if dic["serviço"]==dic_serviço:
                total+=dic["preço"]
                
                
            
    print("total da ordem",total)
            
            
            
   
        
    return id_ordens



def consultar_ordem(Solicitaçoes_serviço,cadastros_veiculos):
    cpf=input("CPF cliente:")
    cpf=cpf.strip()
    
    flag=True
    for placa_1, dados in cadastros_veiculos.items():
        if cpf==dados.cpf_proprietario:
            for id, dados_2 in Solicitaçoes_serviço.items():
                if dados_2["placa"]==placa_1:
                    print(dados_2)
                    flag=False
                 
    
    
    
    if flag:
       print("nao existe ordem de serviço para esse cliente, seu corno") 
       


    