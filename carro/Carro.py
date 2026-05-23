from Database import Database

class Carro:
    def __init__(self, marca, cor, placa):
        self.marca = marca
        self.cor = cor
        self.placa = placa

    def cadastrar(self):
        db = Database()
        res = db.insert_carro(self.marca, self.cor, self.placa)
        return res
    
    def listar(self):
        db = Database()
        res = db.select_carro()
        return res
    
    def buscar_by_id(self, id_carro):
        db = Database()
        res = db.select_Carro_by_id(id_carro)
        return res
    
    def atualizar(self, carro_atualizar):
        db = Database()
        res = db.update_carro(carro_atualizar)
        return res
    
    def deletar(self, id_carro):
        db = Database()
        res = db.delete_carro(id_carro)
        return res