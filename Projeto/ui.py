from service import Service

class UI:
    @staticmethod
    def main():
        op = 0
        while op != 9:
            op = UI.menu()
            if op == 1: UI.cliente_inserir()
            if op == 2: UI.cliente_listar()
            if op == 3: UI.cliente_atualizar()
            if op == 4: UI.cliente_excluir()
            if op == 5: UI.servico_inserir()
            if op == 6: UI.servico_listar()
            if op == 7: UI.servico_atualizar()
            if op == 8: UI.servico_excluir()

    @staticmethod
    def menu():
        print("\n----------- Cadastro de Clientes ----------")
        print("1-Inserir, 2-Listar, 3-Atualizar, 4-Excluir")
        print("----------- Cadastro de Serviços ----------")
        print("5-Inserir, 6-Listar, 7-Atualizar, 8-Excluir")
        print("----------- Outras opções -----------------")
        print("9-Fim")
        try:
            return int(input("Informe uma opção: "))
        except ValueError:
            print("Opção inválida!")
            return 0

    @staticmethod
    def cliente_inserir():
        nome = input("Informe o nome: ")
        email = input("Informe o e-mail: ")
        fone = input("Informe o telefone: ")
        senha = input("Informe a senha: ")
        try:
            Service.cliente_inserir(nome, email, fone, senha)
            print("Cliente inserido com sucesso!")
        except ValueError as erro:
            print(f"Erro ao inserir cliente: {erro}")

    @staticmethod
    def cliente_listar():
        print("\n--- Lista de Clientes ---")
        for obj in Service.cliente_listar():
            print(obj)

    @staticmethod
    def cliente_atualizar():
        UI.cliente_listar()
        try:
            id = int(input("Informe o id do cliente a ser atualizado: "))
            nome = input("Informe o novo nome: ")
            email = input("Informe o novo e-mail: ")
            fone = input("Informe o novo telefone: ")
            senha = input("Informe a nova senha: ")
            Service.cliente_atualizar(id, nome, email, fone, senha)
            print("Cliente atualizado com sucesso!")
        except ValueError as erro:
            print(f"Erro ao atualizar cliente: {erro}")

    @staticmethod
    def cliente_excluir():
        UI.cliente_listar()
        try:
            id = int(input("Informe o id do cliente a ser excluído: "))
            Service.cliente_excluir(id)
            print("Cliente excluído com sucesso!")
        except ValueError as erro:
            print(f"Erro ao excluir cliente: {erro}")

    @staticmethod
    def servico_inserir():
        descricao = input("Informe a descrição: ")
        try:
            valor = float(input("Informe o valor: "))
            Service.servico_inserir(descricao, valor)
            print("Serviço inserido com sucesso!")
        except ValueError as erro:
            print(f"Erro ao inserir serviço: {erro}")

    @staticmethod
    def servico_listar():
        print("\n--- Lista de Serviços ---")
        for obj in Service.servico_listar():
            print(obj)

    @staticmethod
    def servico_atualizar():
        UI.servico_listar()
        try:
            id = int(input("Informe o id do serviço a ser atualizado: "))
            descricao = input("Informe a nova descrição: ")
            valor = float(input("Informe o novo valor: "))
            Service.servico_atualizar(id, descricao, valor)
            print("Serviço atualizado com sucesso!")
        except ValueError as erro:
            print(f"Erro ao atualizar serviço: {erro}")

    @staticmethod
    def servico_excluir():
        UI.servico_listar()
        try:
            id = int(input("Informe o id do serviço a ser excluído: "))
            Service.servico_excluir(id)
            print("Serviço excluído com sucesso!")
        except ValueError as erro:
            print(f"Erro ao excluir serviço: {erro}")

if __name__ == "__main__":
    UI.main()