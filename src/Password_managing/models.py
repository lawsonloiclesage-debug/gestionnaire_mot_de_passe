import sqlite3 as sq

class Data:
    def __init__(self, filename: str = 'data.db'):
        self.filename = filename
        self.conn = sq.connect(self.filename)
        self.cursor = self.conn.cursor()

        main_passwords_infos = ("""
            CREATE TABLE IF NOT EXISTS main_passwords(
            id_main_password int PRIMARY KEY AUTOINCREMENT,
            user_name text NOT NULL,
            main_password text NOT           
            )
            """)
        self.cursor.executemany(main_passwords_infos)
        self.conn.commit()
        self.conn.close()

        accounts_infos = (""""
            CREATE TABLE IF NOT EXISTS accounts(
            id_account int PRIMARY KEY AUTOINCREMENT,
            id_main_password int NOT NULL UNIQUE,
            name_account text NOT NULL,
            password_account text NOT NULL, 
                       
            constraint fk_id_main_password Foreign key (id_main_password)
            references main_passwords_infos(id_main_password)             
            )
            """)
        self.cursor.executemany(accounts_infos)
        self.conn.commit()
        self.conn.close()


    def insert_main_account(self, user_name: str, main_password: str):
        self.cursor.execute("INSERT INTO main_passwords VALUES (?,?)", (user_name, main_password))
        self.conn.commit()
        self.conn.close()


    def insert_account(self, id_main_password : str,  name_account: str, password_account: str):
        self.cursor.execute("INSERT INTO accounts VALUES (?,?,?)", (id_main_password, name_account, password_account))
        self.conn.commit()
        self.conn.close()













