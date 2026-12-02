import tkinter as tk

janela = tk.Tk()
janela.title("Cartão de visita")
janela.geometry("360x200")
janela.configure(bg="black")
janela.resizable(False, False)

faixa_topo = tk.Frame(janela, bg="", height=25, width=360)
faixa_topo.place(x=0, y=0)

lbl_nome = tk.Label(
    janela,
    text="Ysmael Armando Santos Tapia",
    font=("Arial", 18, "bold"),
    fg="blue",  
    bg="black"
)
lbl_nome.place(x=20, y=45)

lbl_curso = tk.Label(
    janela,
    text="Curso: (TI)",
    font=("Arial", 12),
    fg="lightblue",  
    bg="black"
)
lbl_curso.place(x=20, y=85)

lbl_escola = tk.Label(
    janela,
    text="escola: etec alberto santos dumont",
    font=("Arial", 11),
    fg="lightgreen",  
    bg="black"
)
lbl_escola.place(x=20, y=115)

btn_fechar = tk.Button(
    janela,
    text="Fechar",
    font=("Arial", 10, "bold"),
    fg="black",
    bg="gray",  
    command=janela.destroy
)
btn_fechar.place(x=275, y=155, width=65, height=28)

janela.mainloop()
