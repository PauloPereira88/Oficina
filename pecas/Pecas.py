from Database import Database

class Pecas:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def cadastrar(self):
        db = Database()
        res = db.insert_pecas(self.nome, self.preco)
        return res
    
    def listar(self):
        db = Database()
        res = db.select_pecas()
        return res
    
    def buscar_by_id(self, id_peca):
        db = Database()
        res = db.select_Pecas_by_id(id_peca)
        return res
    
    def atualizar(self, peca_atualizar):
        db = Database()
        res = db.update_pecas(peca_atualizar)
        return res
    
    def deletar(self, id_peca):
        db = Database()
        res = db.delete_pecas(id_peca)
        return res
    