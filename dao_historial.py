import mysql.connector

class DaoHistorial:
    def __init__(self):
        self.conn_params = {
            "host": "localhost",
            "user": "root",
            "password": "admin",
            "database": "mayor",
            "ssl_disabled": True
        }

    def ultimos_n(self, n=5):
        """Devuelve las últimas n jugadas del historial"""
        conn = mysql.connector.connect(**self.conn_params)
        cur = conn.cursor(dictionary=True)
        cur.execute("""
            SELECT id, pos0, pos1, pos2, pos3, pos4, fecha
            FROM historial
            ORDER BY id DESC
            LIMIT %s
        """, (n,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows

    def ultima(self):
        """Devuelve la última jugada"""
        rows = self.ultimos_n(1)
        return rows[0] if rows else None

    def insert_desde_jugada(self, nuevo_numero, jugada_actual):
        """
        Inserta una nueva jugada en historial:
        - pos0 = nuevo_numero
        - pos1..pos4 = jugada_actual[:4]
        """
        patron4 = jugada_actual[:4]  # cuatro elementos
        conn = mysql.connector.connect(**self.conn_params)
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO historial (pos0, pos1, pos2, pos3, pos4)
            VALUES (%s, %s, %s, %s, %s)
        """, (nuevo_numero, patron4[0], patron4[1], patron4[2], patron4[3]))
        conn.commit()
        cur.close()
        conn.close()

    def buscar_equivalentes(self, patron4):
        """
        Compara patron4 (pos0,pos1,pos2,pos3) contra (pos1,pos2,pos3,pos4) en historial.
        """
        conn = mysql.connector.connect(**self.conn_params)
        cur = conn.cursor(dictionary=True)
        cur.execute("""
            SELECT id, pos0, pos1, pos2, pos3, pos4, fecha
            FROM historial
            WHERE pos1 = %s AND pos2 = %s AND pos3 = %s AND pos4 = %s
        """, (patron4[0], patron4[1], patron4[2], patron4[3]))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows