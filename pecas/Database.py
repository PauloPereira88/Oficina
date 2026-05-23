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
        else:
            print("ERROR")

    def insert_pecas(self,nome,preco):
        param = (nome, preco)

        self.connect()
        try:
            self.cursor.execute(f'INSERT INTO pecas (nome, preco) VALUES ("{nome}","{preco}");')

            self.conn.commit()

        except Exception as error:
            print(error)

        finally:
            self.close_connection()

    def select_pecas(self):
        self.connect()
        try:
            self.cursor.execute("SELECT * FROM pecas;")
            pecas = self.cursor.fetchall()
            for item in pecas:
                return pecas
            
        except Exception as error:
            print(error)

        finally:
            self.close_connection()

    def select_Pecas_by_id(self, id_Pecas):
        self.connect()
        try:
            self.cursor.execute(f"SELECT * FROM Pecas where id_Pecas={id_Pecas};")
            Pecas = self.cursor.fetchone()
            return Pecas

        except Exception as error:
            print(error)

        finally:
            self.close_connection()

    def update_pecas(self, lista_dados):
        self.connect()
        try:
            self.cursor.execute(f"""
                                UPDATE pecas
                                SET nome = '{lista_dados[1]}',
                                preco = {lista_dados[2]}
                                WHERE id_pecas = {lista_dados[0]};
                                """)
            self.conn.commit()
            return True
        
        except Exception as error:
            print(error)

        finally:
            self.close_connection()

    def delete_pecas(self, id_Pecas):
        self.connect()

        try:
            self.cursor.execute(f"delete from Pecas where id_Pecas={id_Pecas}")
            self.conn.commit()
            print("Peça Deletada com Sucesso!!!")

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
    # banco.insert_pecas(nome="Volante", preco="185")
    # banco.select_Pecas_by_id(id_Pecas= 5)
    # banco.delete_pecas(id_Pecas= 1)