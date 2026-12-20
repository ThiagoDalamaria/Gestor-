"""Validações reutilizáveis e cálculos monetários sem ponto flutuante."""
from decimal import Decimal, InvalidOperation


def formatar_moeda(valor):
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def indicadores(produtos):
    return (
        len(produtos),
        sum(1 for p in produtos if int(p["quantidade"]) <= 5),
        sum((Decimal(str(p["preco"])) * int(p["quantidade"]) for p in produtos),
            Decimal("0.00")),
    )


def validar_produto(nome, codigo, preco_texto, quantidade_texto):
    nome, codigo, preco_texto, quantidade_texto = (
        texto.strip() for texto in (nome, codigo, preco_texto, quantidade_texto)
    )
    if not all((nome, codigo, preco_texto, quantidade_texto)):
        raise ValueError("Preencha todos os campos.")
    if len(nome) > 255:
        raise ValueError("O nome deve ter até 255 caracteres.")
    if not codigo.isascii() or not codigo.isdigit() or len(codigo) > 13:
        raise ValueError("O código deve conter de 1 a 13 dígitos.")
    try:
        preco_texto = preco_texto.replace("R$", "").replace(" ", "")
        if "," in preco_texto:
            preco_texto = preco_texto.replace(".", "").replace(",", ".")
        preco = Decimal(preco_texto)
        if (not preco.is_finite() or preco <= 0 or preco > Decimal("99999999.99")
                or preco != preco.quantize(Decimal("0.01"))):
            raise ValueError
    except (InvalidOperation, ValueError):
        raise ValueError("Informe um preço positivo, com até duas casas decimais.") from None
    try:
        quantidade = int(quantidade_texto)
        if quantidade < 0 or quantidade > 2147483647:
            raise ValueError
    except ValueError:
        raise ValueError("Informe uma quantidade inteira não negativa.") from None
    return nome, codigo, preco, quantidade
