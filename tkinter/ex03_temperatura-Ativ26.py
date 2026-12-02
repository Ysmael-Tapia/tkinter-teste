import tkinter as tk
from tkinter import messagebox


def converter():
    try:
        celsius = float(entrada.get().replace(",", "."))

        fahrenheit = celsius * 9 / 5 + 32

        resultado.config(
            text=f"{celsius:.1f} °C = {fahrenheit:.1f} °F"
        )

    except ValueError:
        messagebox.showerror(
            "Erro",
            "Digite uma temperatura válida!"
        )


def limpar():
    entrada.delete(0, tk.END)
    resultado.config(text="Resultado aparecerá aqui")


janela = tk.Tk()
janela.title("Conversor de temperatura")
janela.geometry("350x220")
janela.resizable(False, False)


texto = tk.Label(
    janela,
    text="Celsius:",
    font=("Arial", 12)
)
texto.grid(row=0, column=0, padx=10, pady=15)


entrada = tk.Entry(janela, font=("Arial", 12))
entrada.grid(row=0, column=1, padx=10, pady=15)


botao_converter = tk.Button(
    janela,
    text="Converter",
    command=converter
)
botao_converter.grid(row=1, column=0, padx=10, pady=10)


botao_limpar = tk.Button(
    janela,
    text="Limpar",
    command=limpar
)
botao_limpar.grid(row=1, column=1, padx=10, pady=10)


resultado = tk.Label(
    janela,
    text="Resultado aparecerá aqui",
    font=("Arial", 12, "bold")
)
resultado.grid(row=2, column=0, columnspan=2, pady=15)


janela.mainloop()