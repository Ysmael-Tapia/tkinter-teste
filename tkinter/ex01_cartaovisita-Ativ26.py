import tkinter as tk
from tkinter import messagebox

def entrar():
    usuario = entrada_usuario.get()
    senha = entrada_senha.get()

    if usuario == "" or senha == "":
        messagebox.showwarning(
            "Atenção",
            "Preencha todos os campos"
        )
    elif usuario == "Ysmael" and senha == "Ysmael8":
        messagebox.showinfo(
            "Login",
            "Bem-vindo(a), aluno(a)!"
        )
    else:
        messagebox.showerror(
            "Erro",
            "Usuário ou senha incorretos"
        )


def limpar():
    entrada_usuario.delete(0, tk.END)
    entrada_senha.delete(0, tk.END)


janela = tk.Tk()
janela.title("Tela de login")
janela.geometry("350x250")
janela.resizable(False, False)


titulo = tk.Label(
    janela,
    text="LOGIN",
    font=("Arial", 20, "bold")
)
titulo.grid(row=0, column=0, columnspan=2, pady=15)


texto_usuario = tk.Label(
    janela,
    text="Usuário:"
)
texto_usuario.grid(row=1, column=0, padx=10, pady=10)


entrada_usuario = tk.Entry(janela)
entrada_usuario.grid(row=1, column=1, padx=10, pady=10)


texto_senha = tk.Label(
    janela,
    text="Senha:"
)
texto_senha.grid(row=2, column=0, padx=10, pady=10)


entrada_senha = tk.Entry(
    janela,
    show="*"
)
entrada_senha.grid(row=2, column=1, padx=10, pady=10)


botao_entrar = tk.Button(
    janela,
    text="Entrar",
    width=12,
    command=entrar
)
botao_entrar.grid(row=3, column=0, padx=10, pady=15)


botao_limpar = tk.Button(
    janela,
    text="Limpar",
    width=12,
    command=limpar
)
botao_limpar.grid(row=3, column=1, padx=10, pady=15)


janela.mainloop()