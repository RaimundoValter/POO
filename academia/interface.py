import tkinter as tk
from tkinter import messagebox

def verificar_login():
    usuario = entry_user.get()
    senha = entry_senha.get()
    
    # Uma validação simples de teste baseada no seu admin
    if usuario == "admin@fittrack.com" and senha == "Admin@2026":
        messagebox.showinfo("Sucesso", "Login bem-sucedido no FitTrack!")
        janela.destroy() # Fecha a tela de login
    else:
        messagebox.showerror("Erro", "Usuário ou senha incorretos.")

# 1. Cria a janela principal
janela = tk.Tk()
janela.title("FitTrack - Login")
janela.geometry("300x200")

# 2. Cria os textos e campos de digitação
label_user = tk.Label(janela, text="E-mail:")
label_user.pack(pady=5)
entry_user = tk.Entry(janela)
entry_user.pack(pady=5)

label_senha = tk.Label(janela, text="Senha:")
label_senha.pack(pady=5)
entry_senha = tk.Entry(janela, show="*") # O show="*" esconde a senha
entry_senha.pack(pady=5)

# 3. Cria o botão de entrar
botao_entrar = tk.Button(janela, text="Entrar", command=verificar_login)
botao_entrar.pack(pady=15)

# 4. Inicia a janela
janela.mainloop()