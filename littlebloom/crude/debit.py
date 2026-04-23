from .config import get_connection

def get_payment_stats():
    """Calcule le pourcentage de paiement pour le graphique Donut"""
    conn = get_connection()
    cursor = conn.cursor()
    
    
    cursor.execute("SELECT COUNT(*) FROM mensualites")
    total = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM mensualites WHERE statut = 'payé'")
    paye = cursor.fetchone()[0]
    
    conn.close()
    
    if total == 0: return 0
    return (paye / total) * 100

def get_student_balance(enfant_id):
    """Vérifie si un enfant spécifique a payé ses mois (badges vert/rouge)"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT mois, statut FROM mensualites WHERE enfant_id = ?", (enfant_id,))
    rows = cursor.fetchall()
    conn.close()
    return rows