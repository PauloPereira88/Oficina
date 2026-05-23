from Cliente import Cliente

while True:
    print("=-" * 12)
    print("Informações de Clientes")
    print("-=" * 12)
    print(" 1 - Cadastrar \n 2 - Listar \n 3 - Atualizar \n 4 - Deletar \n 0 - Sair")
    print("=-" * 12)
    opcao = int(input("Selecione uma Opção: "))
    if opcao == 0:
        break

    elif opcao == 1:
        nome = input("Digite o Nome do Cliente: ")
        cidade = input("Digite a Cidade do Cliente: ")
        estado = input("Digite o Estado do Cliente: ")
        clien = Cliente(nome,cidade,estado)
        res = clien.cadastrar()
        if res == True:
            print("Cadastrado com Sucesso!")

    elif opcao == 2:
        clien = Cliente("","","")
        res = clien.listar()
        for item in res:
            print(f"ID: {item[0]} | {item[1]} | {item[2]} | {item[3]}")

    elif opcao == 3:
        clien = Cliente("","","")
        res1 = clien.listar()
        for item in res1:
            print(f"ID: {item[0]} | {item[1]} | {item[2]} | {item[3]}")

        id_cliente_editar = int(input(f"Digite o ID do Cliente para Atualizar: "))
        cliente_atualizar = list(clien.buscar_by_id(id_cliente_editar))

        print(cliente_atualizar)

        cliente_atualizar[1] = input("Digite o Novo Nome: ")
        cliente_atualizar[2] = input("Digite a Cidade: ")
        cliente_atualizar[3] = input("Digite o Estado: ")

        res2 = clien.atualizar(cliente_atualizar)
        if res2 == True:
            print("=-" * 12)
            print("Atualizado com Sucesso!")

    elif opcao == 4:
        clien = Cliente("","","")
        res = clien.listar()
        for item in res:
            print(f"ID: {item[0]} | {item[1]} | {item[2]} | {item[3]}")

        id_cliente_deletar = int(input("Digite o ID do Cliente para Deletar: "))
        delete_cliente = clien.deletar(id_cliente_deletar)
        if delete_cliente == True:
            print("Deletado com Sucesso!")
            res = clien.listar()
            for item in res:
                print(f"ID: {item[0]} | {item[1]} | {item[2]} | {item[3]}")
        else:
            print("ERRO AO DELETAR!")
