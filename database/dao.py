from database.DB_connect import DBConnect
from model.rifugio import Rifugio
from model.connessione import Connessione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

    @staticmethod
    def get_all_rifugi(year):
        #restituisce tutti i rifugi collegati da almeno un sentiero fino all'anno in questione

        conn = DBConnect.get_connection()
        rifugi = {}

        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT r.*
                FROM rifugio r, connessione c
                WHERE (c.id_rifugio1 = r.id
                OR c.id_rifugio2 = r.id)
                AND c.anno <= %s
                ORDER BY r.nome
                """
        cursor.execute(query,(year,))
        for row in cursor:
            rifugi[row['id']] = Rifugio(**row)
        conn.close()
        cursor.close()
        return rifugi



    @staticmethod
    def get_all_connessioni(rifugi, year):
        """
        Restituisce tutte le connessioni tra rifugi fino all'anno specificato e solo di tipo principale (pathtype=1).
        :param: rifugi: dizionario {rifugio_id: Rifugio} per associare gli oggetti ai loro id.
        :param: year: anno massimo da considerare
        """
        conn = DBConnect.get_connection()
        connessioni = {}

        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT id_rifugio1, id_rifugio2, distanza, difficolta, durata
                FROM connessione
                WHERE anno <= %s
                """
        try:
            cursor.execute(query, (year,))
            for row in cursor:
                rifugio1 = rifugi.get(row['id_rifugio1'])
                rifugio2 = rifugi.get(row['id_rifugio2'])

                if rifugio1 is not None and rifugio2 is not None and (rifugio1, rifugio2) not in connessioni:
                    connessioni[rifugio1, rifugio2] = Connessione(
                        rifugio1,
                        rifugio2,
                        row['distanza'],
                        row['difficolta'],
                        row['durata']
                    )
            conn.close()
            cursor.close()
            return connessioni

        except Exception:
            print("Errore nell'esecuzione della query.")
            return None

