import metier as mt
from collections.abc import Iterable
import models as md


def main_user():
    infos = mt.MainPassword()
    ask_username = infos.user()
    ask_password = infos.password()
    liste = [ask_username, ask_password]
    return liste

def user_insert(user_infos:Iterable[str]):
    infos = mt.MainPassword()
    infos.insert_main_ids(user_infos[0], user_infos[1])


def account():
    account = mt.Verification()
    account_name = account.ask_infos()
    password = generate_password()
    liste = [account_name, password]
    return liste

def account_insert(account_infos:Iterable[str]):
    infos = mt.Verification()
    infos.insert_account_views(account_infos[0], account_infos[1])


def generate_password():
    password = mt.Verification()
    final_password = password.password_generator(23)
    return final_password

def show_account_infos():
    infos = md.Data().select_accounts()
    return infos


def main() -> None:
    print(show_account_infos())


if __name__ == '__main__':
    main()

    ...


