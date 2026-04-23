from .config import get_connection

def get_all_children():
    """Récupère tous les enfants pour le tableau de la page-enfant.py"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, prenom FROM enfants")
    rows = cursor.fetchall()
    conn.close()
    return rows

def add_child(nom, prenom, date_naissance):
    """Ajoute un nouvel enfant via le bouton '+ Ajouter'"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO enfants (nom, prenom, date_naissance) VALUES (?, ?, ?)", 
                   (nom, prenom, date_naissance))
    conn.commit()
    conn.close()