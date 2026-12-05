import sqlite3 as sq

class Data:
    def __init__(self, filename: str = 'data.db'):
        self.filename = filename
        self.conn = sq.connect(self.filename)
        self.cursor = self.conn.cursor()

        main_passwords_infos = ("""
            CREATE TABLE IF NOT EXISTS main_passwords(
            id_main_password integer PRIMARY KEY AUTOINCREMENT,
            user_name text NOT NULL,
            main_password text NOT NULL     
            )
            """)
        self.cursor.execute(main_passwords_infos)
        self.conn.commit()

        accounts_infos = ("""
            CREATE TABLE IF NOT EXISTS accounts(
            id_account integer PRIMARY KEY AUTOINCREMENT,
            id_main_password integer NOT NULL,
            name_account text NOT NULL,
            password_account text NOT NULL,
            
            UNIQUE (id_main_password, name_account),     
            Foreign key (id_main_password)
                references main_passwords(id_main_password) 
                on delete cascade
                on update cascade            
            )
            """)
        self.cursor.execute(accounts_infos)
        self.conn.commit()



    def insert_main_account(self, user_name: str, main_password: str):
        self.cursor.execute("INSERT INTO main_passwords (user_name, main_password) VALUES (?,?)", (user_name, main_password))
        self.conn.commit()



    def insert_account(self, id_main_password : str,  name_account: str, password_account: str):
        self.cursor.execute("INSERT INTO accounts (id_main_password, name_account, password_account) VALUES (?,?,?)", (id_main_password, name_account, password_account))
        self.conn.commit()

    def select_accounts(self):
        self.cursor.execute("SELECT * FROM main_passwords")
        return self.cursor.fetchall()













