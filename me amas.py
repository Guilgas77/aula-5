import tkinter as tk
from tkinter import messagebox

# Controlador de multiplicação
quantidade = 1

# ✅ Encerra todas as janelas com amor
def resposta_sim():
    messagebox.showinfo("Resposta", "Finalmente! Eu também ❤️")
    for janela in janelas_abertas:
        try:
            janela.destroy()
        except:
            pass

# ❌ Multiplica janelas exponencialmente
def resposta_nao():
    global quantidade
    messagebox.showwarning("Ah não!", f"Aguarde... aparecerão {quantidade} janelas!")
    for i in range(quantidade):
        janela.after(i * 100, mostrar_janela)
    quantidade *= 128  # Crescimento exponencial

# 🪟 Lista para rastrear janelas abertas
janelas_abertas = []

# 🪟 Cria nova janela
def mostrar_janela():
    nova = tk.Tk()
    nova.title("Você é o mike?")
    nova.geometry("250x120")

    rotulo = tk.Label(nova, text="Você é o mike?")
    rotulo.pack(pady=10)

    botao_sim = tk.Button(nova, text="Sim", command=resposta_sim)
    botao_sim.pack(side="left", padx=20, pady=20)

    botao_nao = tk.Button(nova, text="Não", command=resposta_nao)
    botao_nao.pack(side="right", padx=20, pady=20)

    janelas_abertas.append(nova)

    nova.mainloop()

# 🚀 Cria a primeira janela
janela = tk.Tk()
janela.title("Você é mike?")
janela.geometry("250x120")

rotulo = tk.Label(janela, text="Você é o mike??")
rotulo.pack(pady=10)

botao_sim = tk.Button(janela, text="Sim", command=resposta_sim)
botao_sim.pack(side="left", padx=20, pady=20)

botao_nao = tk.Button(janela, text="Não", command=resposta_nao)
botao_nao.pack(side="right", padx=20, pady=20)

janelas_abertas.append(janela)

janela.mainloop()
