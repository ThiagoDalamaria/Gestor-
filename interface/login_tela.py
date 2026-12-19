import flet as ft
from mysql.connector import Error

from backend.db import buscar_usuario


def tela_login(page: ft.Page, abrir_dashboard):
    page.title = "Gestor+ - Login"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    campo_usuario = ft.TextField(
        label="Usuário", width=320, prefix_icon=ft.Icons.PERSON, border_radius=10,
    )
    campo_senha = ft.TextField(
        label="Senha", width=320, password=True, can_reveal_password=True,
        prefix_icon=ft.Icons.LOCK, border_radius=10,
    )
    mensagem_status = ft.Text(value="", size=13)

    def realizar_login(e):
        usuario = (campo_usuario.value or "").strip()
        senha = campo_senha.value or ""
        if not usuario or not senha:
            mensagem_status.value = "Preencha usuário e senha."
            mensagem_status.color = ft.Colors.ORANGE
            page.update()
            return
        try:
            dados = buscar_usuario(usuario, strict=True)
        except (Error, ConnectionError):
            mensagem_status.value = "Não foi possível consultar o banco."
            mensagem_status.color = ft.Colors.RED
            page.update()
            return
        # Compatibilidade com a tabela usuarios já usada na versão CLI.
        # A migração para hashes de senha deve ser feita antes de uso em produção.
        if not dados or senha != dados["senha"]:
            mensagem_status.value = "Usuário ou senha inválidos."
            mensagem_status.color = ft.Colors.RED
            page.update()
            return
        campo_senha.value = ""
        abrir_dashboard(usuario)

    campo_senha.on_submit = realizar_login
    botao_entrar = ft.Button(
        content="Entrar", width=320, height=45, icon=ft.Icons.LOGIN,
        bgcolor="#2563EB", color="#F1F5F9", on_click=realizar_login,
    )
    card_login = ft.Container(
        width=420, padding=35, border_radius=20,
        bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.WHITE),
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Image(src="logo_gestor.png", width=230, height=115, fit=ft.BoxFit.CONTAIN),
                ft.Text("Sistema de Gerenciamento de Estoque", size=14,
                        color=ft.Colors.GREY_400),
                ft.Container(height=20), campo_usuario, campo_senha,
                mensagem_status, ft.Container(height=5), botao_entrar,
            ],
        ),
    )
    page.clean()
    page.add(ft.Container(expand=True, alignment=ft.Alignment.CENTER, content=card_login))
