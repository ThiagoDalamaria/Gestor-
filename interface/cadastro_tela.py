import flet as ft
from mysql.connector import Error, IntegrityError

from backend.db import inserir_produto
from backend.regras import validar_produto


def tela_cadastro(page: ft.Page, voltar_dashboard):
    """Tela de cadastro, integrada à mesma tabela consultada pelo dashboard."""
    page.title = "Gestor+ - Cadastrar Produto"
    page.padding = 0
    COR_FUNDO = "#0B111B"
    COR_CARD = "#142138"
    COR_AZUL = "#2563EB"
    COR_TEXTO = "#F1F5F9"
    COR_DIVISOR = "#26364D"

    campo_nome = ft.TextField(label="Nome do produto", hint_text="Ex.: Teclado Mecânico",
                              prefix_icon=ft.Icons.INVENTORY_2, border_radius=10)
    campo_codigo = ft.TextField(label="Código do produto", hint_text="Ex.: 289810",
                                prefix_icon=ft.Icons.QR_CODE, border_radius=10)
    campo_preco = ft.TextField(label="Preço de custo (R$)", hint_text="Ex.: 199,90",
                               prefix_icon=ft.Icons.ATTACH_MONEY, border_radius=10, expand=True)
    campo_quantidade = ft.TextField(label="Quantidade", hint_text="Ex.: 10",
                                    prefix_icon=ft.Icons.NUMBERS, border_radius=10, expand=True)
    mensagem = ft.Text(value="", size=13, weight=ft.FontWeight.W_500)
    campos = (campo_nome, campo_codigo, campo_preco, campo_quantidade)

    def limpar_campos(e=None):
        for campo in campos:
            campo.value = ""
        mensagem.value = ""
        page.update()

    def feedback(texto, cor):
        mensagem.value = texto
        mensagem.color = cor
        page.update()

    def cadastrar(e):
        try:
            valores = validar_produto(*(campo.value or "" for campo in campos))
            resultado = inserir_produto(*valores)
            if resultado is None:
                raise ConnectionError
        except ValueError as erro:
            feedback(str(erro), ft.Colors.RED_400)
            return
        except IntegrityError as erro:
            texto = "Este código já está cadastrado." if erro.errno == 1062 else "Registro inválido."
            feedback(texto, ft.Colors.RED_400)
            return
        except (Error, ConnectionError):
            feedback("Não foi possível cadastrar o produto no banco.", ft.Colors.RED_400)
            return
        for campo in campos:
            campo.value = ""
        feedback("Produto cadastrado com sucesso!", ft.Colors.GREEN_400)

    cabecalho = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            ft.Column(spacing=5, controls=[
                ft.Text("Cadastrar produto", size=30, weight=ft.FontWeight.BOLD),
                ft.Container(width=60, height=4, bgcolor=COR_AZUL, border_radius=5),
            ]),
            ft.OutlinedButton(content="Voltar ao Dashboard", icon=ft.Icons.ARROW_BACK,
                              on_click=lambda e: voltar_dashboard()),
        ],
    )
    formulario = ft.Container(
        width=750, padding=30, border_radius=18, bgcolor=COR_CARD,
        content=ft.Column(spacing=22, controls=[
            ft.Text("Informações do produto", size=20, weight=ft.FontWeight.BOLD),
            ft.Divider(color=COR_DIVISOR),
            campo_nome, campo_codigo,
            ft.Row(spacing=15, controls=[campo_preco, campo_quantidade]),
            mensagem,
            ft.Row(alignment=ft.MainAxisAlignment.END, controls=[
                ft.OutlinedButton(content="Limpar campos", icon=ft.Icons.CLEANING_SERVICES,
                                  on_click=limpar_campos),
                ft.Button(content="Cadastrar produto", icon=ft.Icons.ADD,
                          bgcolor=COR_AZUL, color=COR_TEXTO, height=45, on_click=cadastrar),
            ]),
        ]),
    )
    conteudo = ft.Container(
        expand=True, bgcolor=COR_FUNDO, padding=30,
        content=ft.Column(spacing=30, scroll=ft.ScrollMode.AUTO, controls=[
            cabecalho,
            ft.Container(alignment=ft.Alignment.TOP_CENTER, content=formulario),
        ]),
    )
    page.clean()
    page.add(conteudo)
