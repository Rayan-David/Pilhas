import tkinter as tk

from tkinter import messagebox

#Pilha que armazenará as informações que realizou
pilha_undo = []

#Pilha que armazenará e utilizara para refazer
pilha_redo = []


def adicionar():
    texto = entrada.get()
    
    if texto == "":
        messagebox.showwarning(
            "aviso",
            "Digite alguma coisa"
        )
    return
    #push
    
    pilha_undo.append(texto)
    pilha_redo.clear()
    atualizar_historico()
    
entrada.delete(0,tk.END)
def atualizar_historico():
    lista.delete(0,tk.END)
    
    
janela = tk.Tk()
janela.title("Projeto Pilh - undo e redo")
janela.geometry("500x400")

entrada = tk.Entry(janela, width=50)
entrada.pack(pady=20)

botao_adicionar = tk.Button(janela, text="Adicionar",command=adicionar)

botao_adicionar.pack()

botao_undo=tk.Button(janela,text="Desfazer")
botao_undo.pack(pady=5)

#Refazer
botao_redo = tk.Button(janela,text="Refazer")
botao_redo.pack()

lista = tk.Listbox(janela, width=50, height=10)
lista.pack(pady=20)    
    
janela.mainloop()