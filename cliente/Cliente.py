from Database import Database

class Cliente:
    def __init__(self, nome, cidade, estado):
        self.nome = nome
        self.cidade = cidade
        self.estado = estado

    def cadastrar(self):
        db = Database()
        res = db.insert_cliente(self.nome, self.cidade, self.estado)
        return res
    
    def listar(self):
        db = Database()
        res = db.select_cliente()
        return res

    def buscar_by_id(self, id_cliente):
        db = Database()
        res = db.select_cliente_by_id(id_cliente)
        return res
    
    def atualizar(self, Cliente_atualizar):
        db = Database()
        res = db.update_cliente(Cliente_atualizar)
        return res
    
    def deletar(self, id_cliente):
        db = Database()
        res = db.delete_cliente(id_cliente)
        return res
    