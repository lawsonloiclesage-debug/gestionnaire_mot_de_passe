import string
import secrets
from collections.abc import Callable
import models as md
import random
from dataclasses import dataclass
from Password_managing import models


@dataclass
class MainPassword:
    user_name: str = ""
    password: str = ""


    def password(self, main_password: str):
        while True:
            main_password = input("Enter your password: ")
            if not main_password or len(main_password) < 8:
                continue
            break
        self.password = main_password
        return main_password

    def user(self, user_name):
        while True:
            user_name = input("Enter your username: ")
            if (not user_name or len(user_name) < 5
                    or user_name[0].isdigit() or "-" in user_name
                    or " " in user_name):
                continue
            break
        self.user_name = user_name
        return user_name

    def insert_main_ids(self, user: Callable[[str],str], password: Callable[[str],str]):
        models.Data.insert_main_account(user, password)


class Verification:
    def __init__(self):
        self.models = md
        self.random = random

    def password_generator(self, length: int):
        sample = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
        password = "".join(secrets.choice(sample) for _ in range(length))
        return password

    def ask_infos(self):
        name_account = input("Enter the name of your account: ")
        return name_account


    def insert_account_views(self, name_account, password_account):
        self.models.Data.insert_account(name_account, password_account)











