"""
db.py
Modul pro připojení k MySQL přes proměnné prostředí.

Poznámky:
- pip install mysql-connector-python
- Nastav proměnné prostředí:
  MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE
"""

import os
import mysql.connector
from mysql.connector import Error

def load_db_config_from_env():
    """Načte DB konfiguraci z prostředí a vrátí dict."""
    return {
        "host": os.getenv("MYSQL_HOST", "localhost"),
        "user": os.getenv("MYSQL_USER", "root"),
        "password": os.getenv("MYSQL_PASSWORD", ""),
        "database": os.getenv("MYSQL_DATABASE", "task_manager"),
    }

def pripojeni_db(config=None):
    """
    Vytvoří a vrátí připojení k MySQL.
    - Pokud je `config` předán, použije ho (slouží pro testy).
    - Jinak použije proměnné prostředí.
    Vrací connection nebo None při chybě.
    """
    cfg = config or load_db_config_from_env()
    try:
        conn = mysql.connector.connect(
            host=cfg.get("host"),
            user=cfg.get("user"),
            password=cfg.get("password"),
            database=cfg.get("database")
        )
        return conn
    except Error as e:
        print(f"Chyba připojení k DB: {e}")
        return None
