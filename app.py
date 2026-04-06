from flask import Flask, jsonify, request
from flask_mysqldb import MySQL
from flask_cors import CORS
from config import Config
from services.hospedagem_services import HospedagemService

app = Flask(__name__)
CORS(app) 
app.config.from_object(Config)
mysql = MySQL(app)

# Cria o service dentro do contexto da aplicação
with app.app_context():
    service = HospedagemService(mysql)

# ========== CLIENTES ==========
@app.route("/api/clientes", methods=["POST"])
def criar_cliente():
    data = request.get_json()
    service.criar_cliente(
        data["nome"],
        data["telefone"],
        data["email"]
    )
    return jsonify({"mensagem": "Cliente cadastrado!"}), 201

@app.route("/api/clientes", methods=["GET"])
def listar_clientes():
    return jsonify(service.listar_clientes())

@app.route("/api/cliente/<int:id>", methods=["GET"])
def listar_cliente(id):
    cliente = service.listar_cliente_por_id(id)
    if cliente:
        return jsonify(cliente)
    return jsonify({"erro": "Cliente não encontrado"}), 404

# ========== QUARTOS ==========
@app.route("/api/quartos", methods=["GET"])
def listar_quartos():
    return jsonify(service.listar_quartos())

# ========== RESERVAS ==========
@app.route("/api/reservas", methods=["POST"])
def criar_reserva():
    data = request.get_json()
    sucesso = service.criar_reserva(
        data["id_cliente"],
        data["quarto_num"],
        data["check_in"],
        data["check_out"]
    )
    if sucesso:
        return jsonify({"mensagem": "Reserva criada!"}), 201
    return jsonify({"erro": "Quarto não disponível no período"}), 400

@app.route("/api/reserva/<int:id>", methods=["DELETE"])
def cancelar_reserva(id):
    service.cancelar_reserva(id)
    return jsonify({"mensagem": "Reserva cancelada!"})

@app.route("/api/reservas", methods=["GET"])
def listar_reservas():
    return jsonify(service.listar_reservas())

if __name__ == "__main__":
    app.run(debug=True)