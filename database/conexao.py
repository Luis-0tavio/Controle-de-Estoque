import sqlite3
from utils.caminhos import get_db_path

def conectar():
    """Conecta ao banco de dados SQLite. Se não existir, ele será criado."""
    conn = sqlite3.connect(get_db_path())
    
    # Faz com que as respostas do banco se comportem como dicionários
    conn.row_factory = sqlite3.Row 
    return conn

def inicializar_banco():
    """Cria as tabelas no banco de dados se elas ainda não existirem."""
    conn = conectar()
    cursor = conn.cursor()

    # Tabela de Substratos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS substratos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            material TEXT, modelo TEXT, largura TEXT, comprimento TEXT,
            preco TEXT, marca TEXT, data_compra TEXT, data_validade TEXT,
            data_inicio_uso TEXT, fornecedor TEXT
        )
    """)

    # Tabela de Tintas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tintas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            marca TEXT, cor TEXT, tipo TEXT, quantidade TEXT,
            preco TEXT, data_compra TEXT, data_validade TEXT,
            data_inicio_uso TEXT, fornecedor TEXT
        )
    """)

    # Tabela de Papéis
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS papeis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT, gramatura TEXT, largura TEXT, comprimento TEXT,
            preco TEXT, marca TEXT, data_compra TEXT, data_validade TEXT,
            data_inicio_uso TEXT, fornecedor TEXT
        )
    """)

    # Tabela de Carimbos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS carimbos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            modelo TEXT, tamanho TEXT, preco TEXT, marca TEXT,
            data_compra TEXT, data_validade TEXT, data_inicio_uso TEXT,
            fornecedor TEXT
        )
    """)

    # Tabela de Chapas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chapas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            material TEXT, espessura TEXT, largura TEXT, comprimento TEXT,
            preco TEXT, marca TEXT, data_compra TEXT, data_validade TEXT,
            data_inicio_uso TEXT, fornecedor TEXT
        )
    """)

    conn.commit()
    conn.close()
    print("Banco de dados SQLite inicializado com sucesso!")