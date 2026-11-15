import persistencia
import cadastros


cadastros_clientes = persistencia.carregar_json_clientes()
cadastros_veiculos = persistencia.carregar_json_veiculos()
catalago = persistencia.carregar_json_catalogo()
Solicitaçoes_serviço=persistencia.carregar_Json_Solicitaçoes_serviço()
id = 0
id_ordens=0
while True:
    print(cadastros_clientes)
    print("""
    ===== SISTEMA DE GESTÃO DE OFICINA =====

    1 - Cadastrar cliente
    2 - Cadastrar serviço
    3 - Cadastrar veiculo

    ========================================
    """)

    opçao = int(input("Escolha uma opção: "))


    if opçao == 1:
        id = cadastros.criar_cliente(cadastros_clientes, id)
        persistencia.salvar_json(cadastros_clientes,cadastros_veiculos,catalago,Solicitaçoes_serviço)
    elif opçao == 2:
        cadastros.registro_serviços(catalago)
        persistencia.salvar_json(cadastros_clientes,cadastros_veiculos,catalago,Solicitaçoes_serviço)
        
    elif opçao == 3:
        cadastros.criar_veiculo(cadastros_veiculos)
        persistencia.salvar_json(cadastros_clientes,cadastros_veiculos,catalago,Solicitaçoes_serviço)
        

    # Demais opções do menu serão trabalhadas depois