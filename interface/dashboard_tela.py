import flet as ft
from mysql.connector import Error

from backend.db import listar_produto
from backend.regras import formatar_moeda, indicadores
from interface.cadastro_tela import tela_cadastro


def tela_dashboard(page: ft.Page, usuario: str, sair=None):
    page.title = "Gestor+ - Dashboard"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0

    COR_FUNDO = "#0B111B"
    COR_SIDEBAR = "#0D1625"
    COR_CARD = "#142138"
    COR_TABELA = "#0E1929"
    COR_AZUL = "#2563EB"
    COR_AZUL_HOVER = "#1E3A5F"
    COR_TEXTO = "#F1F5F9"
    COR_TEXTO_SECUNDARIO = "#94A3B8"
    COR_DIVISOR = "#26364D"

    erro_banco = False
    try:
        produtos = listar_produto(strict=True)
    except (ConnectionError, Error):
        produtos = []
        erro_banco = True
    total_produtos, estoque_baixo, valor_total = indicadores(produtos)
    produtos = sorted(produtos, key=lambda p: p["id"], reverse=True)

    item_selecionado = {"nome": "dashboard"}
    botoes_menu = {}
    titulo_pagina = ft.Text("Dashboard", size=30, weight=ft.FontWeight.BOLD)
    status_menu = ft.Text("", color=COR_TEXTO_SECUNDARIO, size=13)

    def selecionar_menu(nome):
        item_selecionado["nome"] = nome
        for chave, item in botoes_menu.items():
            item.bgcolor = COR_AZUL if chave == nome else "transparent"

    def criar_item_menu(nome, texto, icone):
        def clique(e):
            if nome == "cadastro":
                tela_cadastro(page, lambda: tela_dashboard(page, usuario, sair))
                return
            if nome == "sair" and sair:
                sair()
                return
            selecionar_menu(nome)
            if nome in ("dashboard", "produtos"):
                titulo_pagina.value = texto
                estado["todos"] = nome == "produtos"
                status_menu.value = ""
                atualizar_tabela()
            else:
                status_menu.value = f"{texto}: módulo em desenvolvimento."
                page.update()

        def hover(e):
            if item_selecionado["nome"] != nome:
                item.bgcolor = COR_AZUL_HOVER if e.data in ("true", True) else "transparent"
                item.update()

        item = ft.Container(
            height=48, border_radius=10,
            padding=ft.Padding(left=15, right=15, top=0, bottom=0),
            bgcolor=COR_AZUL if nome == "dashboard" else "transparent",
            content=ft.Row(spacing=15, controls=[
                ft.Icon(icone, size=21, color=COR_TEXTO),
                ft.Text(texto, size=14, color=COR_TEXTO, weight=ft.FontWeight.W_500),
            ]),
            on_click=clique, on_hover=hover,
        )
        botoes_menu[nome] = item
        return item

    logo = ft.Container(
        height=80, alignment=ft.Alignment.CENTER_LEFT,
        content=ft.Image(src="logo_gestor.png", width=185, fit=ft.BoxFit.CONTAIN),
    )
    menu_principal = ft.Column(spacing=6, controls=[
        criar_item_menu("dashboard", "Dashboard", ft.Icons.HOME),
        criar_item_menu("produtos", "Produtos", ft.Icons.INVENTORY_2),
        criar_item_menu("cadastro", "Cadastrar produto", ft.Icons.ADD_CIRCLE_OUTLINE),
        criar_item_menu("atualizar", "Atualizar produto", ft.Icons.EDIT_OUTLINED),
        criar_item_menu("movimentacoes", "Movimentações", ft.Icons.SWAP_HORIZ),
        criar_item_menu("estoque", "Estoque", ft.Icons.BAR_CHART),
        criar_item_menu("usuarios", "Usuários", ft.Icons.PEOPLE_OUTLINE),
    ])
    menu_inferior = ft.Column(spacing=6, controls=[
        criar_item_menu("configuracoes", "Configurações", ft.Icons.SETTINGS_OUTLINED),
        criar_item_menu("sair", "Sair", ft.Icons.LOGOUT),
    ])
    sidebar = ft.Container(
        width=250, bgcolor=COR_SIDEBAR, padding=20,
        content=ft.Column(controls=[
            logo, ft.Divider(color=COR_DIVISOR), ft.Container(height=5),
            menu_principal, ft.Container(expand=True),
            ft.Divider(color=COR_DIVISOR), menu_inferior,
        ]),
    )

    cabecalho = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            ft.Column(spacing=5, controls=[
                titulo_pagina, ft.Container(width=60, height=4, bgcolor=COR_AZUL,
                                            border_radius=5),
            ]),
            ft.Container(
                padding=10, border_radius=15, bgcolor=COR_CARD,
                content=ft.Row(spacing=12, controls=[
                    ft.Container(width=45, height=45, border_radius=23, bgcolor="#172554",
                                 alignment=ft.Alignment.CENTER,
                                 content=ft.Icon(ft.Icons.PERSON, color=ft.Colors.BLUE_400,
                                                 size=27)),
                    ft.Column(spacing=1, controls=[
                        ft.Text(usuario, weight=ft.FontWeight.BOLD),
                        ft.Text("Usuário conectado", size=12, color=COR_TEXTO_SECUNDARIO),
                    ]),
                ]),
            ),
        ],
    )

    def criar_card(titulo, valor, descricao, icone, cor):
        return ft.Container(
            expand=True, height=140, padding=22, border_radius=18, bgcolor=COR_CARD,
            content=ft.Row(spacing=12, controls=[
                ft.Container(
                    width=52, height=52, border_radius=15,
                    bgcolor=ft.Colors.with_opacity(0.15, cor),
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(icone, size=28, color=cor),
                ),
                ft.Column(expand=True, spacing=4, alignment=ft.MainAxisAlignment.CENTER,
                          controls=[
                              ft.Text(titulo, size=14),
                              ft.Text(valor, size=25, weight=ft.FontWeight.BOLD),
                              ft.Text(descricao, size=12, color=cor),
                          ]),
            ]),
        )

    cards = ft.Row(spacing=18, controls=[
        criar_card("Produtos cadastrados", "—" if erro_banco else str(total_produtos),
                   "Total de produtos", ft.Icons.INVENTORY_2, ft.Colors.BLUE_400),
        criar_card("Estoque baixo", "—" if erro_banco else str(estoque_baixo),
                   "Até 5 unidades", ft.Icons.WARNING_AMBER, ft.Colors.AMBER_400),
        criar_card("Valor em estoque", "—" if erro_banco else f"R$ {formatar_moeda(valor_total)}",
                   "Valor total dos produtos", ft.Icons.ATTACH_MONEY, ft.Colors.GREEN_400),
    ])

    def badge_quantidade(quantidade):
        if quantidade <= 5:
            cor, fundo = ft.Colors.RED_400, "#451A1A"
        elif quantidade <= 10:
            cor, fundo = ft.Colors.AMBER_400, "#453615"
        else:
            cor, fundo = ft.Colors.BLUE_300, "#172F55"
        return ft.Container(
            width=45, height=30, border_radius=9, bgcolor=fundo, alignment=ft.Alignment.CENTER,
            content=ft.Text(str(quantidade), color=cor, weight=ft.FontWeight.BOLD),
        )

    def criar_linha(produto):
        return ft.DataRow(cells=[
            ft.DataCell(ft.Text(produto["nome"])),
            ft.DataCell(ft.Text(str(produto["codigo"]))),
            ft.DataCell(ft.Text(f'R$ {formatar_moeda(produto["preco"])}')),
            ft.DataCell(badge_quantidade(int(produto["quantidade"]))),
        ])

    estado = {"todos": False}
    titulo_tabela = ft.Text("Produtos recentes", size=20, weight=ft.FontWeight.BOLD)
    vazio = ft.Text(
        "Não foi possível consultar o MySQL." if erro_banco else "Nenhum produto encontrado.",
        color=COR_TEXTO_SECUNDARIO, visible=not produtos,
    )
    tabela = ft.DataTable(
        columns=[ft.DataColumn(ft.Text(c, weight=ft.FontWeight.BOLD))
                 for c in ("Nome", "Código", "Preço", "Qtde")],
        rows=[criar_linha(p) for p in produtos[:5]],
    )

    def atualizar_tabela(e=None):
        termo = (busca.value or "").strip().casefold()
        filtrados = [p for p in produtos if termo in p["nome"].casefold()
                     or termo in str(p["codigo"]).casefold()]
        todos = estado["todos"] or bool(termo)
        titulo_tabela.value = "Produtos" if todos else "Produtos recentes"
        tabela.rows = [criar_linha(p) for p in (filtrados if todos else filtrados[:5])]
        vazio.visible = not tabela.rows
        page.update()

    def ver_todos(e):
        estado["todos"] = True
        selecionar_menu("produtos")
        titulo_pagina.value = "Produtos"
        atualizar_tabela()

    busca = ft.TextField(hint_text="Buscar produto...", width=280, height=48,
                         prefix_icon=ft.Icons.SEARCH, border_radius=12,
                         on_change=atualizar_tabela)
    produtos_recentes = ft.Container(
        padding=20, border_radius=18, bgcolor=COR_CARD,
        content=ft.Column(controls=[
            ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                   controls=[titulo_tabela, busca]),
            ft.Divider(color=COR_DIVISOR),
            ft.Container(bgcolor=COR_TABELA, border_radius=12, padding=5,
                         content=ft.Row(controls=[tabela], scroll=ft.ScrollMode.AUTO)),
            vazio,
            ft.Container(alignment=ft.Alignment.CENTER, content=ft.TextButton(
                content="Ver todos os produtos →", on_click=ver_todos)),
        ]),
    )
    conteudo = ft.Container(
        expand=True, bgcolor=COR_FUNDO, padding=30,
        content=ft.Column(
            spacing=22, scroll=ft.ScrollMode.AUTO,
            controls=[cabecalho, cards, produtos_recentes, status_menu],
        ),
    )
    page.clean()
    page.add(ft.Row(expand=True, spacing=0,
                    vertical_alignment=ft.CrossAxisAlignment.STRETCH,
                    controls=[sidebar, conteudo]))
