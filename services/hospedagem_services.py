from models.hospedagem import Cliente, Quarto, Reserva

class HospedagemService:
    def __init__(self, mysql):
        self.mysql = mysql

    # ----- CLIENTES -----
    def criar_cliente(self, nome, telefone, email):
        cursor = self.mysql.connection.cursor()
        cursor.execute(
            "INSERT INTO clientes (nome, telefone, email) VALUES (%s, %s, %s)",
            (nome, telefone, email)
        )
        self.mysql.connection.commit()
        cursor.close()

    def listar_clientes(self):
        cursor = self.mysql.connection.cursor()
        cursor.execute("SELECT * FROM clientes")
        dados = cursor.fetchall()
        cursor.close()
        return [Cliente(d[0], d[1], d[2], d[3]).to_dict() for d in dados]

    def listar_cliente_por_id(self, id):
        cursor = self.mysql.connection.cursor()
        cursor.execute("SELECT * FROM clientes WHERE id = %s", (id,))
        d = cursor.fetchone()
        cursor.close()
        return Cliente(d[0], d[1], d[2], d[3]).to_dict() if d else None

    # ----- QUARTOS -----
    def listar_quartos(self):
        cursor = self.mysql.connection.cursor()
        cursor.execute("SELECT * FROM quartos")
        dados = cursor.fetchall()
        cursor.close()
        return [Quarto(d[0], d[1], d[2], d[3]).to_dict() for d in dados]

    # ----- RESERVAS -----
    def criar_reserva(self, id_cliente, quarto_num, check_in, check_out):
        cursor = self.mysql.connection.cursor()
        # Verifica se o quarto está disponível no período
        cursor.execute("""
            SELECT COUNT(*) FROM reservas
            WHERE quarto_num = %s AND status = 'ativa'
            AND check_in < %s AND check_out > %s
        """, (quarto_num, check_out, check_in))
        conflito = cursor.fetchone()[0] > 0
        if conflito:
            cursor.close()
            return False
        
        cursor.execute(
            "INSERT INTO reservas (id_cliente, quarto_num, check_in, check_out, status) VALUES (%s, %s, %s, %s, 'ativa')",
            (id_cliente, quarto_num, check_in, check_out)
        )
        self.mysql.connection.commit()
        cursor.close()
        return True

    def cancelar_reserva(self, id):
        cursor = self.mysql.connection.cursor()
        cursor.execute(
            "UPDATE reservas SET status = 'cancelada' WHERE id = %s AND status = 'ativa'",
            (id,)
        )
        self.mysql.connection.commit()
        cursor.close()

    def listar_reservas(self):
        cursor = self.mysql.connection.cursor()
        cursor.execute("SELECT * FROM reservas")
        dados = cursor.fetchall()
        cursor.close()
        return [Reserva(d[0], d[1], d[2], d[3], d[4], d[5]).to_dict() for d in dados]