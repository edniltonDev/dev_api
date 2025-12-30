#lista de tarefas
from flask import Flask, jsonify, request
import json

app = Flask(__name__)

tarefas = [

    {
        "id": 0,
        "responsavel": "Theo",
        "tarefa": "Estudar Flask",
        "status": "Concluida"

    },

    {
        "id": 1,
        "responsavel": "Ed",
        "tarefa": "Estudar Python",
        "status": "Concluida"

    },

    {
        "id": 2,
        "responsavel": "Rose",
        "tarefa": "Estudar JavaScript",
        "status": "Concluida"

    }
]

@app.route('/tarefas/<int:id>/', methods=['GET', 'PUT', 'DELETE'])
def tarefa(id):
    if request.method == 'GET':
        tarefa = tarefas[id]
        return jsonify(tarefa)
    
    elif request.method =='PUT':
        dados = json.loads(request.data)
        tarefas[id] = dados
        return jsonify(dados)
    
    elif request.method == 'DELETE':
        tarefas.pop(id)
        return jsonify({'status': 'sucesso', 'mensagem': 'Registro foi excluido'})

@app.route('/tarefas/', methods=['POST', 'GET'])
def lista_tarefas():
    if request.method == 'POST':
        dados = json.loads(request.data)
        posicao = len(tarefas)
        dados['id'] = posicao
        tarefas.append(dados)
        return jsonify(tarefas[posicao])
    
    elif request.method == 'GET':
        return jsonify(tarefas)
    

if __name__ == '__main__':
    app.run(debug=True)   