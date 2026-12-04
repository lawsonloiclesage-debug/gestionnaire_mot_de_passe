import string
import secrets as sc
import models as md

class MainPassword:
    def __init__(self):
       ...

    def password(self):
        while True:
            main_password = input("Enter your password: ")
            if not main_password or len(main_password) < 8:
                continue
            break
        return main_password

    def user(self):
        while True:
            user_name = input("Enter your username: ")
            if (not user_name or len(user_name) < 5
                    or user_name[0].isdigit() or "-" in user_name
                    or " " in user_name):
                continue
            break
        return user_name

    def insert_main_ids(self, user_name:str, password:str):
        md.Data().insert_main_account(user_name, password)


class Verification:
    def __init__(self):
        self.models = md
        self.secrets = sc

    def password_generator(self, length: int):
        sample = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
        password = "".join(self.secrets.choice(sample) for _ in range(length))
        return password

    def ask_infos(self):
        name_account = input("Enter the name of your account: ")
        return name_account


    def insert_account_views(self, name_account, password_account):
        self.models.Data().insert_account(name_account, password_account)














