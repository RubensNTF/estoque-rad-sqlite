import tkinter as tk
from tkinter import ttk, messagebox
import requests

URL = "http://127.0.0.1:5000"

def listar():
    tabela.delete(*tabela.get_children())

    produtos = requests.get(f"{URL}/produtos").json()

    for p in produtos:
        tabela.insert("", tk.END, values=p)

def cadastrar():
    dados = {
        "nome": txt_nome.get(),
        "categoria": txt_categoria.get(),
        "quantidade": int(txt_quantidade.get()),
        "preco": float(txt_preco.get())
    }

    requests.post(f"{URL}/produtos", json=dados)

    limpar()
    listar()

def buscar():
    id_prod = txt_id.get()

    produto = requests.get(f"{URL}/produtos/{id_prod}").json()

    if "erro" in produto:
        messagebox.showerror("Erro", "Produto não encontrado")
        return

    txt_nome.delete(0, tk.END)
    txt_categoria.delete(0, tk.END)
    txt_quantidade.delete(0, tk.END)
    txt_preco.delete(0, tk.END)

    txt_nome.insert(0, produto[1])
    txt_categoria.insert(0, produto[2])
    txt_quantidade.insert(0, produto[3])
    txt_preco.insert(0, produto[4])

def atualizar():
    id_prod = txt_id.get()

    dados = {
        "nome": txt_nome.get(),
        "categoria": txt_categoria.get(),
        "quantidade": int(txt_quantidade.get()),
        "preco": float(txt_preco.get())
    }

    requests.put(f"{URL}/produtos/{id_prod}", json=dados)

    limpar()
    listar()

def excluir():
    id_prod = txt_id.get()

    requests.delete(f"{URL}/produtos/{id_prod}")

    limpar()
    listar()

def limpar():
    txt_id.delete(0, tk.END)
    txt_nome.delete(0, tk.END)
    txt_categoria.delete(0, tk.END)
    txt_quantidade.delete(0, tk.END)
    txt_preco.delete(0, tk.END)

def selecionar(event):
    item = tabela.selection()

    if item:
        valores = tabela.item(item[0], "values")

        limpar()

        txt_id.insert(0, valores[0])
        txt_nome.insert(0, valores[1])
        txt_categoria.insert(0, valores[2])
        txt_quantidade.insert(0, valores[3])
        txt_preco.insert(0, valores[4])

janela = tk.Tk()
janela.title("Controle de Estoque")

tk.Label(text="ID").grid(row=0, column=0)
txt_id = tk.Entry()
txt_id.grid(row=0, column=1)

tk.Label(text="Nome").grid(row=1, column=0)
txt_nome = tk.Entry()
txt_nome.grid(row=1, column=1)

tk.Label(text="Categoria").grid(row=2, column=0)
txt_categoria = tk.Entry()
txt_categoria.grid(row=2, column=1)

tk.Label(text="Quantidade").grid(row=3, column=0)
txt_quantidade = tk.Entry()
txt_quantidade.grid(row=3, column=1)

tk.Label(text="Preço").grid(row=4, column=0)
txt_preco = tk.Entry()
txt_preco.grid(row=4, column=1)

tk.Button(text="Listar", command=listar).grid(row=5, column=0)
tk.Button(text="Buscar ID", command=buscar).grid(row=5, column=1)

tk.Button(text="Cadastrar", command=cadastrar).grid(row=6, column=0)
tk.Button(text="Atualizar", command=atualizar).grid(row=6, column=1)

tk.Button(text="Excluir", command=excluir).grid(row=7, column=0)
tk.Button(text="Limpar", command=limpar).grid(row=7, column=1)

tabela = ttk.Treeview(
    columns=("id","nome","categoria","quantidade","preco"),
    show="headings"
)

tabela.heading("id", text="ID")
tabela.heading("nome", text="Nome")
tabela.heading("categoria", text="Categoria")
tabela.heading("quantidade", text="Quantidade")
tabela.heading("preco", text="Preço")

tabela.grid(row=8, column=0, columnspan=2)

tabela.bind("<<TreeviewSelect>>", selecionar)

janela.mainloop()