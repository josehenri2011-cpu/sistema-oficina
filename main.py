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
    4 - ordem serviço

    ========================================
    """)

    opçao = int(input("Escolha uma opção: "))


    if opçao == 1:
        id = cadastros.criar_cliente(cadastros_clientes, id)
        persistencia.salvar_clientes(cadastros_clientes)
    elif opçao == 2:
        cadastros.registro_serviços(catalago)
        persistencia.salvar_catalogo(catalago)
    elif opçao == 3:
        cadastros.criar_veiculo(cadastros_veiculos)
        persistencia.salvar_veiculos(cadastros_veiculos)
    
    elif opçao ==4:
        id_ordens = cadastros.criar_ordem_serviço(id_ordens, Solicitaçoes_serviço, cadastros_veiculos, catalago)
        persistencia.salvar_solicitacoes_servico(Solicitaçoes_serviço)

    # Demais opções do menu serão trabalhadas depois