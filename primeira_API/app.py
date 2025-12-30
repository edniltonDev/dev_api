# Além de importar o Flask vamos importar o jsonify (p/ retornar um JSON)
from flask import Flask, jsonify, request # não é requests com (s) do python
import json # para retornar um json ao invés de string




app = Flask(__name__)

@app.route('/<int:id>')
def pessoa(id):
    return jsonify({   #retorna o json() com um dicionário.
            'id': id,
            'nome': "Theo",
            'profissao': 'Programador',
            'idade': 5
            })


# @app.route('/somah/<int:valor1>/<int:valor2>')
# def somah(valor1, valor2):
#     return jsonify({
#         'somah': valor1 + valor2
#     })


# obs no postan> Docs> Body> raw> JSON: coloquei {"valores" [ 10, 15, 20"]}

@app.route('/numeros', methods=['POST'])
def numeros():
    dados = json.loads(request.data) # retorna os dados do body no postman( import resquet)
    print(dados)
    return "numeros"


@app.route('/soma', methods=['POST'])
def soma():
    dados = json.loads(request.data) # retorna os dados do body no postman( import resquet)
    total = sum(dados['valores'])
    return jsonify({
        'soma': total
    })


@app.route('/soma2', methods=['POST', 'GET'])
def soma2():
    if request.method == 'POST': # se requisicao for post 
        dados = json.loads(request.data) # retorna os dados do body no postman( import resquet)
        total = sum(dados['valores']) # armazena na variavel total e soma os dados da chave valores no postman

    elif request.method == 'GET': # se requisicao for get
        total = 10 + 10 # na variavel total some os valores definidos
    return jsonify({
        'soma2': total
    })







if __name__ == '__main__':
    app.run(debug=True)
