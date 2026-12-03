import sqlite3 as sq

class Data:
    def __init__(self, filename: str = 'data.db'):
        self.filename = filename
        self.conn = sq.connect(self.filename)
        self.cursor = self.conn.cursor()







