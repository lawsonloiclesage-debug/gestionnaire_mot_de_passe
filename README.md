# Password Manager

A local password manager written in Python using SQLite and Tkinter. Currently a work in progress.

## Structure

- `src/Password_managing/models.py` — SQLite database setup and queries (`main_passwords` and `accounts` tables)
- `src/Password_managing/metier.py` — Input validation, password generation (`secrets`), and business logic
- `src/Password_managing/interface.py` — Tkinter GUI (early stage)
- `src/Password_managing/__init__.py` — CLI entry point

## Requirements

- Python 3.x
- Standard library (`sqlite3`, `tkinter`, `secrets`)

## Running

```bash
python src/Password_managing/__init__.py
```
