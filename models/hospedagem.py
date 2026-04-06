class Cliente:
    def __init__(self, id, nome, telefone, email):
        self.id = id
        self.nome = nome
        self.telefone = telefone
        self.email = email

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "telefone": self.telefone,
            "email": self.email
        }


class Quarto:
    def __init__(self, numero, tipo, preco, disponivel):
        self.numero = numero
        self.tipo = tipo
        self.preco = float(preco)
        self.disponivel = bool(disponivel)

    def to_dict(self):
        return {
            "numero": self.numero,
            "tipo": self.tipo,
            "preco": self.preco,
            "disponivel": self.disponivel
        }


class Reserva:
    def __init__(self, id, id_cliente, quarto_num, check_in, check_out, status):
        self.id = id
        self.id_cliente = id_cliente
        self.quarto_num = quarto_num
        self.check_in = check_in
        self.check_out = check_out
        self.status = status

    def to_dict(self):
        return {
            "id": self.id,
            "id_cliente": self.id_cliente,
            "quarto_num": self.quarto_num,
            "check_in": str(self.check_in),
            "check_out": str(self.check_out),
            "status": self.status
        }