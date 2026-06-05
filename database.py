import sqlite3


class Database:

    def __init__(self):
        self.db = sqlite3.connect('trades.db')
        self.cursor = self.db.cursor()

        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""
			CREATE TABLE IF NOT EXISTS trades (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				pair TEXT,
				result TEXT,
				rr REAL
			)
		""")
        self.db.commit()

    def add_trade(self, trade):
        self.cursor.execute("""
			INSERT INTO trades (pair, result, rr) VALUES (?,?,?)
		""", (trade.pair, trade.result, trade.rr,))
        self.db.commit()

    def get_trades(self):
        self.cursor.execute("""
            SELECT id, pair, result, rr FROM trades
        """)
        rows = self.cursor.fetchall()
        return rows

    def delete_trade(self, trade_num):
        trades = self.get_trades()
        if trade_num < 1 or trade_num > len(trades):
            return False
        trade_id = trades[trade_num - 1][0]
        self.cursor.execute("""
            DELETE FROM trades WHERE id = ?
        """, (trade_id,))
        self.db.commit()

        return True

    def close(self):
        self.db.close()
