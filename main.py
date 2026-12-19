"""Ponto de entrada do Gestor+ (Flet)."""
from pathlib import Path

import flet as ft

from interface.login_tela import tela_login
from interface.dashboard_tela import tela_dashboard


def main(page: ft.Page):
    def abrir_login():
        tela_login(page, abrir_dashboard)

    def abrir_dashboard(usuario):
        tela_dashboard(page, usuario, sair=abrir_login)

    abrir_login()


if __name__ == "__main__":
    ft.run(main, assets_dir=str(Path(__file__).resolve().parent / "assets"))
