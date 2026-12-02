import tkinter as tk
from tkinter import messagebox


contador = 0


def aumentar():
    global contador

    contador += 1
    numero.config(text=str(contador))

    if contador >= 100:
        numero.config(fg="yellow")
    else:
        numero.config(fg="black")

    if contador == 100:
        messagebox.showinfo("Parabéns", "Você chegou a 100!")

    
    if contador >= 1000:
        numero.config(fg="red")
    else:
        numero.config(fg="black")

    if contador == 1000:
        messagebox.showinfo("Parabéns", "Você chegou a 1000!")


def zerar():
    global contador

    contador = 0
    numero.config(text=str(contador), fg="black")


def diminuir():
    global contador

    if contador > 0:
        contador -= 1

    numero.config(text=str(contador))

    if contador >= 10:
        numero.config(fg="red")
    else:
        numero.config(fg="black")


janela = tk.Tk()
janela.title("Contador de cliques")
janela.geometry("400x400")
janela.resizable(False, False)


numero = tk.Label(
    janela,
    text="0",
    font=("Arial", 40, "bold"),
    fg="black"
)
numero.pack(pady=20)


botao_aumentar = tk.Button(
    janela,
    text="+1",
    font=("Arial", 14),
    command=aumentar
)
botao_aumentar.pack(pady=5)


botao_diminuir = tk.Button(
    janela,
    text="-1",
    font=("Arial", 14),
    command=diminuir
)
botao_diminuir.pack(pady=5)


botao_zerar = tk.Button(
    janela,
    text="Zerar",
    font=("Arial", 14),
    command=zerar
)
botao_zerar.pack(pady=5)


janela.mainloop()
