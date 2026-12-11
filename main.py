import persistencia
import cadastros
import relatorios


cadastros_clientes = persistencia.carregar_json_clientes()
cadastros_veiculos = persistencia.carregar_json_veiculos()
catalago = persistencia.carregar_json_catalogo()
Solicitaçoes_serviço=persistencia.carregar_Json_Solicitaçoes_serviço()

id = 0
id_ordens=0

for chave in Solicitaçoes_serviço.keys():
    identificador=int(chave)
    id_ordens=max(id_ordens,identificador)

for dados in cadastros_clientes.values():
    
    
    identificador=int(dados["ID"])
    id=max(id,identificador)
    

while True:
    print("""
    ===== SISTEMA DE GESTÃO DE OFICINA =====

    1 - Cadastrar cliente
    2 - Cadastrar serviço
    3 - Cadastrar veiculo
    4 - Ordem serviço
    5 - Consultar ordem serviço
    6 - Relatorios

    ========================================
    """)
    try:
        opçao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Opção inválida. Por favor, escolha uma opção válida.")
        continue

    if opçao == 1:
        id = cadastros.criar_cliente(cadastros_clientes, id)
        persistencia.salvar_clientes(cadastros_clientes)
    elif opçao == 2:
        cadastros.registro_serviços(catalago)
        persistencia.salvar_catalogo(catalago)
    elif opçao == 3:
        cadastros.criar_veiculo(cadastros_veiculos,cadastros_clientes)
        persistencia.salvar_veiculos(cadastros_veiculos)
    
    elif opçao ==4:
        id_ordens = cadastros.criar_ordem_serviço(id_ordens, Solicitaçoes_serviço, cadastros_veiculos, catalago)
        persistencia.salvar_solicitacoes_servico(Solicitaçoes_serviço)
    
    elif opçao==5:
        cadastros.consultar_ordem(Solicitaçoes_serviço,cadastros_veiculos)
    
    elif opçao==6:
        relatorios.faturamento_total_ordens(Solicitaçoes_serviço,catalago)
        relatorios.serviço_mais_solicitado(Solicitaçoes_serviço, catalago)
    else:
        print("Opção inválida. Por favor, escolha uma opção válida.Seu animal!!")
    # Demais opções do menu serão trabalhadas depois