import tkinter as tk

janela = tk.Tk()
janela.title("Mudando o visual")
janela.geometry("400x400")
janela.resizable(False, False)

cor = tk.StringVar(value="lightblue")
tamanho = tk.IntVar(value=16)

def atualizar_visual():
    janela.config(bg=cor.get())

    texto.config(
        bg=cor.get(),
        font=("Arial", tamanho.get())
    )

    escolha.config(
        text=f"Cor: {cor.get()} | Letra: {tamanho.get()}"
    )

def restaurar():
    cor.set("lightblue")
    tamanho.set(16)
    atualizar_visual()

titulo = tk.Label(
    janela,
    text="Personalize sua janela",
    font=("Arial", 16, "bold"),
    bg="lightblue"
)
titulo.pack(pady=10)

texto = tk.Label(
    janela,
    text="Este é o meu texto",
    font=("Arial", 16),
    bg="lightblue"
)
texto.pack(pady=10)

tk.Label(
    janela,
    text="Escolha a cor de fundo:",
    bg="lightblue"
).pack()

tk.Radiobutton(
    janela,
    text="Azul claro",
    variable=cor,
    value="lightblue",
    command=atualizar_visual,
    bg="lightblue"
).pack()

tk.Radiobutton(
    janela,
    text="Verde claro",
    variable=cor,
    value="lightgreen",
    command=atualizar_visual,
    bg="lightblue"
).pack()

tk.Radiobutton(
    janela,
    text="Amarelo",
    variable=cor,
    value="lightyellow",
    command=atualizar_visual,
    bg="lightblue"
).pack()

tk.Radiobutton(
    janela,
    text="Rosa",
    variable=cor,
    value="pink",
    command=atualizar_visual,
    bg="lightblue"
).pack()

tk.Label(
    janela,
    text="Escolha o tamanho da letra:",
    bg="lightblue"
).pack(pady=5)

tk.Radiobutton(
    janela,
    text="Pequena (12)",
    variable=tamanho,
    value=12,
    command=atualizar_visual,
    bg="lightblue"
).pack()

tk.Radiobutton(
    janela,
    text="Média (16)",
    variable=tamanho,
    value=16,
    command=atualizar_visual,
    bg="lightblue"
).pack()

tk.Radiobutton(
    janela,
    text="Grande (22)",
    variable=tamanho,
    value=22,
    command=atualizar_visual,
    bg="lightblue"
).pack()

escolha = tk.Label(
    janela,
    text="Cor: lightblue | Letra: 16",
    bg="lightblue"
)
escolha.pack(pady=10)

tk.Button(
    janela,
    text="Restaurar",
    command=restaurar
).pack(pady=5)

janela.mainloop()