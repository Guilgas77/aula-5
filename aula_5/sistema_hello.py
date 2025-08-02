# 🖼️ Importa os módulos necessários para criar a interface gráfica
import tkinter as tk
from tkinter import messagebox

# 🗨️ Função chamada quando o botão "sim" é clicado
def resposta_sim():
    messagebox.showinfo("Resposta", "Eu também! ❤️")
    janela.destroy()  # Encerra a janela

# 🗨️ Função chamada quando o botão "não" é clicado
def resposta_nao():
    messagebox.showwarning("Hmm...", "Tente novamente...")
    janela.destroy()  # Fecha a janela atual
    mostrar_janela()  # Reabre a mesma janela

# 🪟 Função que constrói a janela GUI
def mostrar_janela():
    global janela
    global entrada_nome

    # Cria nova janela
    janela = tk.Tk()
    janela.title("Pergunta do Coração")
    janela.geometry("300x150")

    # Cria rótulo
    rotulo = tk.Label(janela, text="Você me ama?")
    rotulo.pack(pady=10)

    # Campo de entrada para nome (opcional)
    entrada_nome = tk.Entry(janela)
    entrada_nome.pack(pady=5)

    # Botão "sim" encerra tudo com amor
    botao_sim = tk.Button(janela, text="Sim", command=resposta_sim)
    botao_sim.pack(side="left", padx=30, pady=20)

    # Botão "não" fecha e reabre a janela
    botao_nao = tk.Button(janela, text="Não", command=resposta_nao)
    botao_nao.pack(side="right", padx=30, pady=20)

    janela.mainloop()

# 🚀 Inicializa o loop chamando a função principal
mostrar_janela()
