"""Compatibilidade da interface de terminal com o backend atual."""
from backend.db import (
    get_conn, inserir_produto, listar_produto, buscar_por_nome,
    remover_por_id, atualizar_produto, buscar_usuario,
)
