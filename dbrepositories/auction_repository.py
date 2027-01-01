from database import get_db

class AuctionRepository:

    @staticmethod
    def restart_demo_auctions():
        """Starta om avslutade exempelauktioner, så att sidan aldrig är tom"""
        db = get_db()
        expired = db.execute(
            """
            SELECT id FROM auctions
            WHERE is_demo = 1
            AND datetime(end_datetime) <= datetime('now', 'localtime')
            """
        ).fetchall()
        for row in expired:
            db.execute("DELETE FROM bids WHERE auction_id = ?", (row["id"],))
            # Olika längd, så att alla inte slutar samtidigt
            db.execute(
                """
                UPDATE auctions
                SET end_datetime = strftime('%Y-%m-%dT%H:%M', 'now', 'localtime', '+' || ? || ' days')
                WHERE id = ?
                """,
                (7 + row["id"] % 7, row["id"])
            )
        if expired:
            db.commit()

    @staticmethod
    def get_all():
        return get_db().execute(
            """
            SELECT * FROM auctions
            ORDER BY id DESC
            """
        ).fetchall()

    @staticmethod
    def get_active():
        return get_db().execute(
            """
            SELECT * FROM auctions
            WHERE datetime(end_datetime) > datetime('now', 'localtime')
            ORDER BY end_datetime ASC
            """
        ).fetchall()

    @staticmethod
    def get_completed_with_bids():
        """Hämta avslutade auktioner som har bud"""
        return get_db().execute(
            """
            SELECT a.* FROM auctions a
            WHERE datetime(a.end_datetime) <= datetime('now', 'localtime')
            AND EXISTS (SELECT 1 FROM bids WHERE auction_id = a.id)
            ORDER BY a.end_datetime DESC
            """
        ).fetchall()

    @staticmethod
    def get_by_id(auction_id):
        return get_db().execute(
            "SELECT * FROM auctions WHERE id = ?",
            (auction_id,)
        ).fetchone()

    @staticmethod
    def search(keyword):
        return get_db().execute(
            """
            SELECT * FROM auctions
            WHERE title LIKE ?
            AND datetime(end_datetime) > datetime('now', 'localtime')
            ORDER BY id DESC
            """,
            (f"%{keyword}%",)
        ).fetchall()

    @staticmethod
    def create(title, description, starting_bid, end_datetime, category='Övrigt'):
        db = get_db()
        db.execute(
            """
            INSERT INTO auctions (title, description, starting_bid, end_datetime, category)
            VALUES (?, ?, ?, ?, ?)
            """,
            (title, description, starting_bid, end_datetime, category)
        )
        db.commit()

    @staticmethod
    def delete(auction_id):
        db = get_db()
        db.execute(
            "DELETE FROM auctions WHERE id = ?",
            (auction_id,)
        )
        db.commit()

    @staticmethod
    def update(auction_id, title, description, starting_bid, end_datetime, category):
        """Uppdatera en befintlig auktion"""
        db = get_db()
        db.execute(
            """
            UPDATE auctions 
            SET title = ?, description = ?, starting_bid = ?, end_datetime = ?, category = ?
            WHERE id = ?
            """,
            (title, description, starting_bid, end_datetime, category, auction_id)
        )
        db.commit()

    @staticmethod
    def like(auction_id):
        db = get_db()
        db.execute(
            "UPDATE auctions SET likes = likes + 1 WHERE id = ?",
            (auction_id,)
        )
        db.commit()

    @staticmethod
    def dislike(auction_id):
        db = get_db()
        db.execute(
            "UPDATE auctions SET dislikes = dislikes + 1 WHERE id = ?",
            (auction_id,)
        )
        db.commit()

    @staticmethod
    def get_all_categories():
        """Hämta alla unika kategorier"""
        result = get_db().execute(
            "SELECT DISTINCT category FROM auctions WHERE category IS NOT NULL ORDER BY category"
        ).fetchall()
        return [row['category'] for row in result]

    @staticmethod
    def filter_auctions(category=None, min_price=None, max_price=None, end_time=None, show_all=False):
        """Filtrera auktioner efter kategori, prisintervall och sluttid"""
        query = "SELECT * FROM auctions WHERE 1=1"
        params = []
        
        # Filtrera endast pågående om inte show_all
        if not show_all:
            query += " AND datetime(end_datetime) > datetime('now', 'localtime')"
        
        # Filtrera efter kategori
        if category and category != 'Alla':
            query += " AND category = ?"
            params.append(category)
        
        # Filtrera efter min pris
        if min_price:
            query += " AND starting_bid >= ?"
            params.append(min_price)
        
        # Filtrera efter max pris
        if max_price:
            query += " AND starting_bid <= ?"
            params.append(max_price)
        
        # Filtrera efter sluttid (inom X timmar)
        if end_time:
            query += " AND datetime(end_datetime) <= datetime('now', 'localtime', '+' || ? || ' hours')"
            params.append(end_time)
        
        query += " ORDER BY end_datetime ASC"
        
        return get_db().execute(query, params).fetchall()
