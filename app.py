from flask import Flask, jsonify, request

app = Flask(__name__)

funcionarios= [
    {"id": 1, "nome": "Lucas Davi", "cargo": "desenvolvedor", "salario": 3000.00},
    {"id": 2, "nome": "marcelo lee", "cargo": "estagiario", "salario": 850.00}
]

@app.route("/")
def home():
    return "<h1>API rodando</h1>" 

@app.route('/funcionarios', methods=['GET'])
def listar_funcionarios():
    return jsonify(funcionarios), 200

@app.route('/funcionarios/<int:id>', methods=['GET'])
def buscar_funcionario(id):
    for funcionario in funcionarios:
        if funcionario["id"] == id:
            return jsonify(funcionario), 200

    return jsonify({"erro": "Funcionário não encontrado"}), 404

@app.route('/funcionarios', methods=['POST'])
def cadastrar_funcionario():
    novo = request.get_json()
    novo['id'] = len(funcionarios) + 1
    funcionarios.append(novo)
    return jsonify({"mensagem": "Funcionário cadastrado com sucesso!", "dados": novo}), 200

@app.route('/funcionarios/<int:id>', methods=['PUT'])
def atualizar_funcionario(id):
    dados = request.get_json()

    for funcionario in funcionarios:
        if funcionario["id"] == id:
            funcionario["nome"] = dados["nome"]
            funcionario["cargo"] = dados["cargo"]
            funcionario["salario"] = dados["salario"]

            return jsonify({
                "mensagem": "Funcionário atualizado com sucesso!",
                "dados": funcionario
            }), 200

    return jsonify({"erro": "Funcionário não encontrado"}), 404

@app.route('/funcionarios/<int:id>', methods=['DELETE'])
def deletar_funcionario(id):
    for funcionario in funcionarios:
        if funcionario["id"] == id:
            funcionarios.remove(funcionario)

            return jsonify({
                "mensagem": "Funcionário removido com sucesso!"
            }), 200

    return jsonify({"erro": "Funcionário não encontrado"}), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)