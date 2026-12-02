import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Pedido de Lanchonete")
janela.geometry("350x350")
janela.resizable(False, False)

hamburguer = tk.BooleanVar()
batata = tk.BooleanVar()
refrigerante = tk.BooleanVar()
suco = tk.BooleanVar()

titulo = tk.Label(
    janela,
    text="Lanchonete",
    font=("Arial", 18, "bold")
)
titulo.pack(pady=10)

tk.Checkbutton(
    janela,
    text="Hambúrguer - R$ 18,00",
    variable=hamburguer
).pack(anchor="w", padx=50)

tk.Checkbutton(
    janela,
    text="Batata frita - R$ 10,00",
    variable=batata
).pack(anchor="w", padx=50)

tk.Checkbutton(
    janela,
    text="Refrigerante - R$ 6,00",
    variable=refrigerante
).pack(anchor="w", padx=50)

tk.Checkbutton(
    janela,
    text="Suco - R$ 7,00",
    variable=suco
).pack(anchor="w", padx=50)

resultado = tk.Label(
    janela,
    text="Total: R$ 0,00",
    font=("Arial", 14, "bold")
)
resultado.pack(pady=15)


def calcular_total():
    total = 0

    if hamburguer.get():
        total += 18

    if batata.get():
        total += 10

    if refrigerante.get():
        total += 6

    if suco.get():
        total += 7

    if total == 0:
        messagebox.showwarning(
            "Atenção",
            "Selecione pelo menos um produto!"
        )
    else:
        resultado.config(
            text=f"Total: R$ {total:.2f}".replace(".", ",")
        )


def novo_pedido():
    hamburguer.set(False)
    batata.set(False)
    refrigerante.set(False)
    suco.set(False)

    resultado.config(text="Total: R$ 0,00")


botao_calcular = tk.Button(
    janela,
    text="Calcular total",
    command=calcular_total
)
botao_calcular.pack(pady=5)

botao_novo = tk.Button(
    janela,
    text="Novo pedido",
    command=novo_pedido
)
botao_novo.pack(pady=5)

janela.mainloop()