"""Acesso ao MySQL. A tabela de produtos existente chama-se cadastro."""

import os
from decimal import Decimal
from pathlib import Path

import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", ""),
    "password": os.getenv("DB_PASS", ""),
    "database": os.getenv("DB_NAME", "bdverifica"),
    "charset": "utf8mb4",
}


def get_conn():
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except Error as erro:
        print(f"Erro ao conectar ao banco: {erro}")
        return None


def _executar(sql, valores=(), *, leitura=None, strict=False):
    conn = get_conn()
    if conn is None:
        if strict:
            raise ConnectionError("Não foi possível conectar ao MySQL.")
        return None

    cursor = None
    try:
        cursor = conn.cursor(dictionary=leitura is not None)
        cursor.execute(sql, valores)
        if leitura == "todos":
            return cursor.fetchall()
        if leitura == "um":
            return cursor.fetchone()
        conn.commit()
        return cursor.lastrowid, cursor.rowcount
    except Error:
        if leitura is None:
            conn.rollback()
        if strict:
            raise
        return None
    finally:
        if cursor is not None:
            cursor.close()
        if conn.is_connected():
            conn.close()


def inserir_produto(nome: str, codigo: str, preco: Decimal, quantidade: int):
    resultado = _executar(
        "INSERT INTO cadastro (nome, codigo, preco, quantidade) "
        "VALUES (%s, %s, %s, %s)",
        (nome, codigo, preco, quantidade),
        strict=True,
    )
    return resultado[0]


def listar_produto(*, strict=False):
    """Produtos reais da tabela cadastro; strict diferencia erro de lista vazia."""
    return _executar(
        "SELECT idcadastro AS id, nome, codigo, preco, quantidade "
        "FROM cadastro ORDER BY idcadastro",
        leitura="todos", strict=strict,
    ) or []


def buscar_por_nome(nome: str):
    return _executar(
        "SELECT idcadastro AS id, nome, codigo, preco, quantidade "
        "FROM cadastro WHERE LOWER(nome) = LOWER(%s)",
        (nome,), leitura="todos",
    ) or []


def atualizar_produto(produto_id: int, nome: str, codigo: str,
                      preco: Decimal, quantidade: int):
    resultado = _executar(
        "UPDATE cadastro SET nome = %s, codigo = %s, preco = %s, "
        "quantidade = %s WHERE idcadastro = %s",
        (nome, codigo, preco, quantidade, produto_id),
    )
    return resultado[1] if resultado else 0


def remover_por_id(produto_id: int):
    resultado = _executar(
        "DELETE FROM cadastro WHERE idcadastro = %s", (produto_id,),
    )
    return resultado[1] if resultado else 0


def buscar_usuario(usuario: str, *, strict=False):
    return _executar(
        "SELECT id, usuario, senha FROM usuarios WHERE usuario = %s",
        (usuario,), leitura="um", strict=strict,
    )
