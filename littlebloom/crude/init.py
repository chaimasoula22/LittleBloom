from .config import get_connection
import os

def initialize_db():
    conn = get_connection()
    # Chemin vers ton fichier SQL
    sql_path = os.path.join(os.path.dirname(__file__), '..', 'Base de donnees', 'create.sql')
    
    with open(sql_path, 'r') as f:
        conn.executescript(f.read())
        
    conn.close()
    print("Base de données initialisée avec succès.")