import tkinter as tk
from tkinter import messagebox
janela = tk.Tk()
janela.title("Demonstracao Educacional de Keylogger")
janela.geometry("600x400")
aviso = tk.Label(janela, text="Laboratorio educacional - eventos de teclado", font=("Arial", 12))
aviso.pack(pady=15)
campo_texto = tk.Entry(janela, width=50)
campo_texto.pack(pady=10)
resultado = tk.Text(janela, width=65, height=12)
resultado.pack(pady=10)
def registrar_texto():
    texto = campo_texto.get()
    resultado.insert(tk.END, texto + "\n")
    campo_texto.delete(0, tk.END)
botao = tk.Button(janela, text="Registrar texto", command=registrar_texto)
botao.pack(pady=10)
janela.mainloop()