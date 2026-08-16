import os
import sys

def resource_path(relative_path):
    """
    Retorna o caminho absoluto para os recursos, seja rodando do 
    código fonte (.py) ou do executável compilado (.exe).
    """
    try:
        # Quando compilado pelo PyInstaller
        base_path = sys._MEIPASS
    except AttributeError:
        # Quando rodando via script normal
        # Sobe uma pasta, já que este arquivo está dentro de 'utils/'
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
    return os.path.join(base_path, relative_path)

def get_db_path():
    """Retorna o caminho seguro para o arquivo de banco de dados SQLite."""
    pasta_db = os.path.join(os.path.abspath("."), "db")
    if not os.path.exists(pasta_db):
        os.makedirs(pasta_db)
    return os.path.join(pasta_db, "estoque.db")