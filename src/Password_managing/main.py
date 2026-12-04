from models import Data as dt
import metier as mt
from collections.abc import Iterable, Callable


def ask_user():
    infos = mt.MainPassword()
    ask_username = infos.user()
    ask_password = infos.password()
    liste = [ask_username, ask_password]
    return liste

def insert(user_infos:Iterable[str]):
    infos = mt.MainPassword()
    infos.insert_main_ids(user_infos[0], user_infos[1])

def generate_password():
    password = mt.Verification()
    final_password = password.password_generator(23)
    return final_password

def main() -> None:
    insert(ask_user())
    print(generate_password())

if __name__ == '__main__':
    main()

    ...


