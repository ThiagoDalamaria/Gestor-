# Gestor+

![Gestor+](assets/logo_gestor.png)

Sistema desktop de gerenciamento de produtos e estoque, desenvolvido em Python com interface Flet e persistência em MySQL. O projeto evoluiu de uma aplicação de terminal para uma interface gráfica modular, preservando o banco de dados existente.

## Funcionalidades

| Módulo | Estado |
|---|---|
| Login | Interface Flet, validação de credenciais no MySQL e exibição do usuário autenticado |
| Dashboard | Indicadores calculados sobre dados reais e tabela dos últimos cinco cadastros |
| Cadastro | Formulário gráfico, validação, gravação parametrizada no MySQL e retorno ao painel recalculado |
| Produtos | Listagem e filtro por nome ou código na interface |
| Atualização e remoção | Disponíveis no backend e na versão CLI; telas gráficas pendentes |
| Movimentações e estoque | Módulos planejados |
| Usuários e configurações | Módulos planejados |

A identidade visual utiliza tema escuro, logotipo próprio, destaque azul na navegação e cores de alerta para quantidade. O dashboard não contém dados fictícios, relógio ou rodapé de status. Estoque baixo significa até cinco unidades; entre seis e dez, a quantidade é exibida em amarelo. O valor total é calculado como a soma de preço de custo × quantidade de cada produto, com `Decimal`.

## Tecnologias

- Python 3.13
- Flet 1.1.4 (versão informada no ambiente de desenvolvimento)
- MySQL e MySQL Connector/Python
- python-dotenv e Decimal

## Arquitetura

```text
Gestor-/
├── assets/
│   └── logo_gestor.png
├── backend/
│   ├── __init__.py
│   ├── db.py
│   └── regras.py
├── interface/
│   ├── __init__.py
│   ├── login_tela.py
│   ├── dashboard_tela.py
│   └── cadastro_tela.py
├── tests/
├── main.py
├── schema.sql
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

Os arquivos da antiga interface de terminal e o protótipo CustomTkinter permanecem no repositório como código legado. `main.py` é o ponto de entrada atual.

- **Interface:** componentes, layout, navegação e feedback.
- **Regras:** validação de produto, indicadores e formatação monetária.
- **Backend:** consultas parametrizadas, conexão e transações MySQL.

Fluxo: **Login → MySQL → Dashboard → Cadastro → MySQL → Dashboard atualizado**.

## Banco de dados

A aplicação utiliza o schema configurado em `DB_NAME`, inicialmente `bdverifica`, e as tabelas existentes:

| Tabela | Campos |
|---|---|
| `cadastro` | `idcadastro`, `nome`, `codigo`, `preco`, `quantidade` |
| `usuarios` | `id`, `usuario`, `senha` |

Todas as operações de produto utilizam `cadastro`, sem criar uma tabela concorrente chamada `produtos`. Para uma instalação vazia, selecione um schema no MySQL e execute `schema.sql`. Em um banco existente, preserve os dados; confirme a estrutura e a restrição UNIQUE de `codigo` antes de usá-lo.

## Execução no Windows

1. Clone o repositório e abra sua pasta no PyCharm.
2. Crie e ative um ambiente virtual (se ainda não existir).

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
Copy-Item .env.example .env
```

3. Edite localmente `.env` com os parâmetros do MySQL. Nunca publique esse arquivo.
4. Utilize um usuário de teste já cadastrado no banco local. Esta versão usa o formato legado de senhas em texto puro; não utilize credenciais reais ou de produção.
5. Execute:

```powershell
py main.py
```

O CRUD de terminal pode ser acessado separadamente com `py menu.py`, para fins de estudo.

## Testes

```powershell
py -m unittest discover -s tests
```

Os testes de regras são independentes de um servidor MySQL. A autenticação, gravação e renderização desktop precisam também ser verificadas no ambiente real.

## Próximas etapas

- Concluir telas de atualização e remoção.
- Registrar entradas, vendas, transferências e outras movimentações com histórico.
- Manter sidebar fixa entre telas.
- Migrar senhas legadas para hashes seguros antes de uso em produção e implementar níveis de acesso.
- Relatórios, testes de integração e evolução da documentação.

## Autor

Thiago Dias Dalamaria — estudante de Engenharia de Software. Projeto de portfólio voltado à prática de desenvolvimento back-end, bancos de dados relacionais e construção de interfaces desktop.
