from database.conexao import conectar

def buscar_todos_itens(tabela):
    """Busca todos os itens de uma tabela específica."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM {tabela}")
    
    # Transformamos as linhas em listas para o Treeview ler facilmente
    linhas = [list(row) for row in cursor.fetchall()]
    conn.close()
    return linhas

def inserir_item(tabela, valores):
    """Insere um novo item genérico (recebe uma lista de valores)."""
    conn = conectar()
    cursor = conn.cursor()
    
    # Cria os curingas (?, ?, ?) dependendo da quantidade de itens na lista
    placeholders = ",".join(["?"] * len(valores))
    
    # O NULL no início é para o campo 'id' (que é gerado automaticamente pelo banco)
    query = f"INSERT INTO {tabela} VALUES (NULL, {placeholders})"
    
    cursor.execute(query, tuple(valores))
    conn.commit()
    conn.close()

def deletar_item(tabela, id_item):
    """Remove um item pelo seu ID numérico exclusivo."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(f"DELETE FROM {tabela} WHERE id = ?", (id_item,))
    conn.commit()
    conn.close()

def atualizar_item(tabela, id_item, valores):
    """Atualiza um item existente baseado no seu ID."""
    conn = conectar()
    cursor = conn.cursor()
    
    # Pega os nomes de todas as colunas da tabela, exceto a coluna "id"
    cursor.execute(f"PRAGMA table_info({tabela})")
    colunas = [col[1] for col in cursor.fetchall() if col[1] != 'id']
    
    # Monta a query dinâmica: "coluna1 = ?, coluna2 = ?"
    set_clause = ", ".join([f"{col} = ?" for col in colunas])
    query = f"UPDATE {tabela} SET {set_clause} WHERE id = ?"
    
    # Junta os novos valores com o ID no final da tupla
    parametros = tuple(valores) + (id_item,)
    
    cursor.execute(query, parametros)
    conn.commit()
    conn.close()