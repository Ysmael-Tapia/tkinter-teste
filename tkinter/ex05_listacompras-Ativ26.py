import tkinter as tk
from tkinter import messagebox

# Função para atualizar a quantidade de itens
def atualizar_total():
    quantidade = lista.size()
    total.config(text=f"Itens: {quantidade}")

# Função para adicionar um item
def adicionar():
    item = entrada.get().strip()

    if item == "":
        messagebox.showwarning(
            "Atenção",
            "Digite um item para adicionar!"
        )
    else:
        lista.insert(tk.END, item)
        entrada.delete(0, tk.END)
        atualizar_total()

# Função para remover um item selecionado
def remover():
    selecionado = lista.curselection()

    if selecionado:
        lista.delete(selecionado[0])
        atualizar_total()
    else:
        messagebox.showinfo(
            "Aviso",
            "Selecione um item para remover!"
        )

# Função para limpar a lista inteira
def limpar_lista():
    resposta = messagebox.askyesno(
        "Confirmar",
        "Deseja apagar todos os itens?"
    )

    if resposta:
        lista.delete(0, tk.END)
        atualizar_total()

# Criando a janela
janela = tk.Tk()
janela.title("Lista de compras")
janela.geometry("400x400")
janela.resizable(False, False)

# Título
titulo = tk.Label(
    janela,
    text="MINHA LISTA DE COMPRAS",
    font=("Arial", 16, "bold")
)
titulo.grid(row=0, column=0, columnspan=2, pady=15)

# Campo para digitar o item
entrada = tk.Entry(
    janela,
    font=("Arial", 12),
    width=25
)
entrada.grid(row=1, column=0, padx=10, pady=10)

# Botão adicionar
botao_adicionar = tk.Button(
    janela,
    text="Adicionar",
    command=adicionar
)
botao_adicionar.grid(row=1, column=1, padx=5)

# Lista de compras
lista = tk.Listbox(
    janela,
    width=40,
    height=10,
    exportselection=False
)
lista.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

# Contador de itens
total = tk.Label(
    janela,
    text="Itens: 0",
    font=("Arial", 12, "bold")
)
total.grid(row=3, column=0, columnspan=2, pady=5)

# Botão remover
botao_remover = tk.Button(
    janela,
    text="Remover selecionado",
    command=remover
)
botao_remover.grid(row=4, column=0, padx=5, pady=10)

# Botão limpar lista
botao_limpar = tk.Button(
    janela,
    text="Limpar lista",
    command=limpar_lista
)
botao_limpar.grid(row=4, column=1, padx=5, pady=10)

# Executando a janela
janela.mainloop()