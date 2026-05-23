import mysql.connector

class Database:
    def __init__(self, banco = "Oficina"):
        self.banco = banco
        self.local = 'localhost'
        self.username = 'root'
        self.password = ''
        
    def connect (self):
        self.conn = mysql.connector.connect(host='localhost', database= self.banco, user='root', password='')
        if self.conn.is_connected():
            self.cursor = self.conn.cursor()
            # print("Conectado com Sucesso!!!")
            print("=-" * 20)
        
        else:
            print("ERROR")
     
    def insert_carro(self, marca, cor, placa):
        param = (marca, cor, placa)

        self.connect()
        try:
            self.cursor.execute(f'INSERT INTO carro (marca, cor, placa) VALUES ("{marca}","{cor}","{placa}");')
            self.conn.commit()

        except Exception as error:
            print(error)

        finally:
            self.close_connection()
             
    def select_carro(self):
        self.connect()
        try:
            self.cursor.execute(f"select * from carro;")
            carro = self.cursor.fetchall()
            for item in carro:
                return carro

        except Exception as error:
            print(error)

        finally:
            self.close_connection()

    def select_Carro_by_id(self, id_carro):
        self.connect()

        try:
            self.cursor.execute(f"select * from carro where id_carro='{id_carro}';")
            Carro = self.cursor.fetchone()
            return list(Carro)

        except Exception as error:
            print(error)

        finally:
            self.close_connection()

    def update_carro(self, lista_dados):
        self.connect()

        try:
            self.cursor.execute(f"""
                                update carro
                                set marca = '{lista_dados[1]}',
                                cor = '{lista_dados[2]}',
                                placa = '{lista_dados[3]}'
                                where id_carro = '{lista_dados[0]}';
                                """)
            self.conn.commit()
            return True
        
        except Exception as error:
            print(error)

        finally:
            self.close_connection()

    def delete_carro(self, id_carro):
        self.connect()

        try:
            self.cursor.execute(f"Delete from carro where id_carro={id_carro};")
            self.conn.commit()

        except Exception as error:
            print(error)

        finally:
            self.close_connection()

    def close_connection(self):
        if self.conn.is_connected():
            self.cursor.close()
            self.conn.close()

if __name__=="__main__":
    banco = Database()
    banco.connect()
    # banco.insert_carro(marca='chevrot', cor='branco', placa='jestrh4')
    # banco.select_Carro_by_id(id_carro= 4)
    # banco.delete_carro(id_carro= 4)