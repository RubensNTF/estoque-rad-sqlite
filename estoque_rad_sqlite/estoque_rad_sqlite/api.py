from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Criar banco automaticamente
def criar_banco():
    conn = sqlite3.connect("estoque.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        categoria TEXT NOT NULL,
        quantidade INTEGER NOT NULL,
        preco REAL NOT NULL
    )
    """)

    conn.commit()
    conn.close()

criar_banco()

@app.route("/")
def inicio():
    return {"mensagem": "API funcionando"}

@app.route("/produtos", methods=["GET"])
def listar_produtos():
    conn = sqlite3.connect("estoque.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    conn.close()

    return jsonify(produtos)

@app.route("/produtos/<int:id>", methods=["GET"])
def buscar_produto(id):
    conn = sqlite3.connect("estoque.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos WHERE id=?", (id,))
    produto = cursor.fetchone()

    conn.close()

    if produto:
        return jsonify(produto)

    return {"erro": "Produto não encontrado"}

@app.route("/produtos", methods=["POST"])
def cadastrar_produto():

    dados = request.json

    conn = sqlite3.connect("estoque.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO produtos(nome,categoria,quantidade,preco)
    VALUES(?,?,?,?)
    """, (
        dados["nome"],
        dados["categoria"],
        dados["quantidade"],
        dados["preco"]
    ))

    conn.commit()
    conn.close()

    return {"mensagem": "Produto cadastrado"}

@app.route("/produtos/<int:id>", methods=["PUT"])
def atualizar_produto(id):

    dados = request.json

    conn = sqlite3.connect("estoque.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE produtos
    SET nome=?, categoria=?, quantidade=?, preco=?
    WHERE id=?
    """, (
        dados["nome"],
        dados["categoria"],
        dados["quantidade"],
        dados["preco"],
        id
    ))

    conn.commit()
    conn.close()

    return {"mensagem": "Produto atualizado"}

@app.route("/produtos/<int:id>", methods=["DELETE"])
def excluir_produto(id):

    conn = sqlite3.connect("estoque.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM produtos WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return {"mensagem": "Produto excluído"}

if __name__ == "__main__":
    app.run(debug=True)