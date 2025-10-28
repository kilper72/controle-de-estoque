import sqlite3
from flask import Flask, request, jsonify, render_template 
app = Flask(__name__)

def conectar():
    return sqlite3.connect('banco.db')

def criar_tabela():
    con = conectar()
    con.execute('''
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            nome TEXT NOT NULL,                  
            preco INTEGER NOT NULL,
            descricao TEXT,   
            image_url TEXT      
        )
    ''')
    con.commit()
    con.close()

criar_tabela()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/produtos', methods=['GET'])
def listar():
    con = conectar()
    cur = con.cursor()
    cur.execute('SELECT * FROM produtos')
    dados = cur.fetchall()
    con.close()

    produtos = [{'id': a[0], 'nome': a[1], 'preco': a[2], 'descricao': a[3], 'image_url': a[4]} for a in dados]
    return jsonify(produtos)

@app.route('/produtos', methods=['POST'])
def adicionar():
    novo = request.get_json()
    nome = novo.get('nome')
    preco = novo.get('preco')
    descricao = novo.get('descricao')
    image_url = novo.get('image_url')

    con = conectar()
    cur = con.cursor()
    cur.execute('INSERT INTO produtos (nome, preco, descricao, image_url) VALUES (?, ?, ?, ?)', (nome, preco, descricao, image_url))
    con.commit()
    con.close()
    return jsonify({'message': 'Produto adicionado com sucesso'}), 201

@app.route('/produtos/<int:id>', methods=['PUT'])
def atualizar(id):
    dados = request.get_json()
    nome = dados.get('nome')
    preco = dados.get('preco')
    descricao = dados.get('descricao')
    image_url = dados.get('image_url')

    con = conectar()
    cur = con.cursor()
    cur.execute('UPDATE produtos SET nome = ?, preco = ?, descricao = ?, image_url = ? WHERE id = ?',(nome, preco, descricao, image_url, id)
    )
    con.commit()
    
    con.close()
    return jsonify({'message': f'Produto {id} atualizado com sucesso'})

@app.route('/produtos/<int:id>', methods=['DELETE'])
def delete_produto(id):
    con = conectar()
    cursor = con.cursor()
    cursor.execute('DELETE FROM produtos WHERE id = ?', (id,))
    con.commit()

    con.close()
    return jsonify({'message': f'Produto {id} excluído com sucesso'})

if __name__ == '__main__':
    app.run(debug=True)