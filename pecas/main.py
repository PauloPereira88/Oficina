from Pecas import Pecas

while True:
    print("=-" * 12)
    print("Informações de Peças")
    print("=-" * 12)
    print(" 1 - Cadastrar \n 2 - Listar \n 3 - Atualizar \n 4 - Deletar \n 0 - Sair")
    print("=-" * 12)
    opcao = int(input("Digite uma Opção: "))
    if opcao == 0:
        break

    elif opcao == 1:
        nome = input("Digite o Nome da Peça: ")
        valor = float(input("Digite o Valor da Peça: "))
        pes = Pecas(nome,valor)
        res = pes.cadastrar()

    elif opcao == 2:
        pes = Pecas("","")
        res = pes.listar()
        for item in res:
            print(f"ID: {item[0]} | {item[1]} | {item[2]}")

    elif opcao == 3:
        pes = Pecas("","")
        res = pes.listar()
        for item in res:
            print(f"ID: {item[0]} | {item[1]} | {item[2]}")

        id_peca_editar = int(input("Digite o ID da Peça para Atualizar: "))
        peca_atualizar = list(pes.buscar_by_id(id_peca_editar))

        print(peca_atualizar)

        peca_atualizar[1] = input("Nova Peça: ")
        peca_atualizar[2] = float(input("Novo Valor: "))

        result = pes.atualizar(peca_atualizar)
        if result == True:
            print("Atualizado com Sucesso!")

    elif opcao == 4:
        pes = Pecas("","")
        res = pes.listar()
        for item in res:
            print(f"ID: {item[0]} | {item[1]} | {item[2]}")

        id_peca_deletar = int(input("Digite o ID da Peça para Deletar: "))
        delete_peca = pes.deletar(id_peca_deletar)
        if delete_peca == True:
            print("Deletado com Sucesso: ")
            res = pes.listar()
            for item in res:
                print(f"ID: {item[0]} | {item[1]} | {item[2]}")

        else:
            print("ERROR ao DELETAR")