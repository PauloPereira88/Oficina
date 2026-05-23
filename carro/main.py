from Carro import Carro

while True:
    print("=-" * 12)
    print("Informações do Veiculo")
    print("=-" * 12)
    print(" 1 - Cadastrar \n 2 - Listar \n 3 - Atualizar \n 4 - Deletar \n 0 - Sair")
    print("-=" * 12)

    opcao = int(input("Selecione uma das Opcões: "))

    if opcao == 0:
        break

    elif opcao == 1:
        marca = input("Digite a Marca do Veiculo: ")
        cor = input("Digite a Cor do Veiculo: ")
        placa = input("Digite a Placa do Veiculo: ")
        car = Carro(marca, cor, placa)
        res = car.cadastrar()
        if res == True:
            print("VEICULO CADASTRADO COM SUCESSO!!!")

    elif opcao == 2:
        car = Carro ("","","")
        res = car.listar()
        for item in res:
            print(f"ID: {item[0]} | {item[1]} | {item[2]} | {item[3]}")

    elif opcao == 3:
        car = Carro("","","")
        res = car.listar()
        for item in res:
            print(f"ID: {item[0]} | {item[1]} | {item[2]} | {item[3]}")

        id_carro_editar = int(input(f"Digite o ID do Veiculo para Atualizar: "))
        carro_atualizar = car.buscar_by_id(id_carro_editar)

        print(carro_atualizar)

        carro_atualizar[1] = input("Digite a Nova Marca de Veiculo: ")
        carro_atualizar[2] = input("Digite a Nova Cor do Veiculo: ")
        carro_atualizar[3] = input("Digite a Nova Placa do Veiculo: ")

        res = car.atualizar(carro_atualizar)
        if res == True:
            print("=-" * 12)
            print("Veiculo Atualizado com Sucesso!!!")

    elif opcao == 4:
        car = Carro("","","")
        res = car.listar()
        for item in res:
            print(f"ID: {item[0]} | {item[1]} | {item[2]} | {item[3]}")

        id_carro_deletar = int(input(f"Digite o ID do Veiculo Para Deletar: "))
        delete_carro = car.deletar(id_carro_deletar)
        if delete_carro == True:
            print("Deletado com Sucesso!")
            res = car.listar()
            for item in res:
                print(f"ID: {item[0]} | {item[1]} | {item[2]} | {item[3]}")
        else:
            print("Deletado com Sucesso!!!")
