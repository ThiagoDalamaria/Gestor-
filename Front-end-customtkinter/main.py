import customtkinter as ctk
from tkinter import messagebox
from db import buscar_usuario


# Aparência
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Janela
janela = ctk.CTk()
janela.title("Login - Sistema de Estoque")
janela.geometry("500x400")
janela.resizable(False, False)

# Frame central
frame = ctk.CTkFrame(janela, width=350, height=300)
frame.pack(expand=True)

# Logo/Título
titulo = ctk.CTkLabel(
    frame,
    text="📦 Gestor+",
    font=("Segoe UI", 28, "bold")
)
titulo.pack(pady=(30, 5))

subtitulo = ctk.CTkLabel(
    frame,
    text="Sistema de Gerenciamento",
    font=("Segoe UI", 14)
)
subtitulo.pack(pady=(0, 25))

# Usuário
label_usuario = ctk.CTkLabel(
    frame,
    width=260,
    text="Usuário:"
)
label_usuario.pack(anchor="w", padx=40)

entrada_usuario = ctk.CTkEntry(
    frame,
    width=260,
    placeholder_text="Digite seu usuário"
)
entrada_usuario.pack(pady=(5, 15))

# Senha
label_senha = ctk.CTkLabel(
    frame,
    width=260,
    text="Senha:"
)
label_senha.pack(anchor="w", padx=40)

entrada_senha = ctk.CTkEntry(
    frame,
    width=260,
    show="*",
    placeholder_text="Digite sua senha"
)
entrada_senha.pack(pady=(5, 20))

# Botão
btn_login = ctk.CTkButton(
    frame,
    text="Entrar",
    width=200
)
btn_login.pack()

janela.mainloop()
