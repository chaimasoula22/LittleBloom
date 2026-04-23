
import sqlite3
import os

def get_connection():
    # Crée le chemin vers la base de données à la racine du projet
    db_path = os.path.join(os.path.dirname(__file__), '..', 'little_bloom.db')
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row  
    return conn