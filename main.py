import crud

def menu():
    while True:
        print("==== SISTEMA DE LIVROS ====")
        print("1 - Cadastrar")
        print("2 - Consultar")
        print("3 - Excluir")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1":
            crud.cadastrar()
        elif op == "2":
            crud.consultar()
        elif op == "3":
            crud.excluir()
        elif op == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida\n")

menu()