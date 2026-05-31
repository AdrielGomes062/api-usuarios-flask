from flask import Flask, request, jsonify
from database import criar_tabela
from models import (
    criar_usuario,
    listar_usuarios,
    atualizar_usuario,
    deletar_usuario
)

app = Flask(__name__)


@app.route('/')
def home():
    return "API rodando 🚀"


# CREATE
@app.route('/usuarios', methods=['POST'])
def criar():
    dados = request.json

    nome = dados['nome']
    email = dados['email']

    return jsonify(criar_usuario(nome, email))


# READ
@app.route('/usuarios', methods=['GET'])
def listar():
    return jsonify(listar_usuarios())


# UPDATE
@app.route('/usuarios/<int:id>', methods=['PUT'])
def atualizar(id):
    dados = request.json

    nome = dados['nome']
    email = dados['email']

    return jsonify(
        atualizar_usuario(id, nome, email)
    )


# DELETE
@app.route('/usuarios/<int:id>', methods=['DELETE'])
def deletar(id):
    return jsonify(
        deletar_usuario(id)
    )


if __name__ == '__main__':
    criar_tabela()
    app.run(debug=True)