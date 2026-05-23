import mysql.connector

class Database:
    def __init__(self, banco = "Oficina"):
        self.banco = banco
        self.local = 'localhost'
        self.username = 'root'
        self.password = ''

    def connect (self):
        self.conn = mysql.connector.connect(host="localhost", database= self.banco, user="root", password="")
        if self.conn.is_connected():
            self.cursor = self.conn.cursor()
        else:
            print("ERRO")

    def insert_cliente(self, nome, cidade, estado):
        param = (nome, cidade, estado)

        self.connect()
        try:
            self.cursor.execute(f'INSERT INTO CLIENTE (nome,cidade,estado) VALUES ("{nome}","{cidade}","{estado}");')
            
            self.conn.commit()

        except Exception as error:
            print(error)

        finally:
            self.close_connection()

    def select_cliente(self):
        self.connect()
        try:
            self.cursor.execute("SELECT * FROM cliente;")
            cliente = self.cursor.fetchall()
            for item in cliente:
                return cliente
        
        except Exception as error:
            print(error)

        finally:
            self.close_connection()

    def select_cliente_by_id(self,id_cliente):
        self.connect()
        try:
            self.cursor.execute(f"select * from cliente where id_cliente='{id_cliente}'")
            cliente = self.cursor.fetchone()
            return list(cliente)

        except Exception as error:
            print(error)

        finally:
            self.close_connection()
            
    def update_cliente(self,lista_dados):
        self.connect()
        try:
            self.cursor.execute(f"""
                                UPDATE cliente
                                SET nome = '{lista_dados[1]}',
                                cidade = '{lista_dados[2]}',
                                estado = '{lista_dados[3]}'
                                WHERE id_cliente = {lista_dados[0]};
                                """)
            self.conn.commit()
            return True
        
        except Exception as error:
            print(error)
        
        finally:
            self.close_connection()

    def delete_cliente(self, id_cliente):
        self.connect()

        try:
            self.cursor.execute(f"delete from cliente where id_cliente={id_cliente};")
            self.conn.commit()
            print("Cliente Deletado com Sucesso!!!")
            
        except Exception as error:
            print(error)

        finally:
            self.close_connection()

    def close_connection(self):
        if self.conn.is_connected():
            self.cursor.close()
            self.conn.close()
            # print("Conexão Encerrada!")

if __name__=="__main__":
    banco = Database()
    banco.connect()