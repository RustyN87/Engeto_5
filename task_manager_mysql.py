"""
task_manager_mysql.py
Vylepseny Task Manager - pracuje s MySQL přes pripojeni_db()

author : Radim Novotný
email  : r.novotny@centrum.cz

Poznámky:
- pip install mysql-connector-python
- DB konfiguraci lze nastavit přes proměnné prostředí:
  MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE
"""

import os
import mysql.connector
from mysql.connector import Error
from datetime import datetime

# Povolené stavy
VALID_STATUSES = ("Nezahájeno", "Probíhá", "Hotovo")

# -------------------------
# Připojení k databázi
# -------------------------
def pripojeni_db(config=None):
    """
    Vytvoří připojení k MySQL DB podle proměnných prostředí nebo předaného configu.
    Pokud je config předán, použije ho (např. pro testovací DB).
    """
    cfg = config or {
        "host": os.getenv("MYSQL_HOST", "localhost"),
        "user": os.getenv("MYSQL_USER", "root"),
        "password": os.getenv("MYSQL_PASSWORD", ""),
        "database": os.getenv("MYSQL_DATABASE", "task_manager")
    }
    try:
        conn = mysql.connector.connect(
            host=cfg["host"],
            user=cfg["user"],
            password=cfg["password"],
            database=cfg["database"]
        )
        return conn
    except Error as e:
        print(f"Chyba připojení k DB: {e}")
        return None

# -------------------------
# CRUD funkce
# -------------------------

def add_task(conn, nazev, popis):
    if not nazev or not nazev.strip():
        raise ValueError("Název nesmí být prázdný")
    if not popis or not popis.strip():
        raise ValueError("Popis nesmí být prázdný")

    sql = "INSERT INTO ukoly (nazev, popis, stav) VALUES (%s, %s, %s)"
    vals = (nazev.strip(), popis.strip(), "Nezahájeno")
    cursor = conn.cursor()
    cursor.execute(sql, vals)
    conn.commit()
    last_id = cursor.lastrowid
    cursor.close()
    return last_id

def get_tasks(conn, stavy=("Nezahájeno", "Probíhá")):
    if not stavy:
        return []
    placeholders = ','.join(['%s'] * len(stavy))
    sql = f"SELECT id, nazev, popis, stav, datum_vytvoreni FROM ukoly WHERE stav IN ({placeholders}) ORDER BY datum_vytvoreni"
    cursor = conn.cursor(dictionary=True)
    cursor.execute(sql, tuple(stavy))
    rows = cursor.fetchall()
    cursor.close()
    return rows

def get_all_tasks(conn):
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, nazev, popis, stav, datum_vytvoreni FROM ukoly ORDER BY datum_vytvoreni")
    rows = cursor.fetchall()
    cursor.close()
    return rows

def update_task_status(conn, task_id, new_status):
    if new_status not in ("Probíhá", "Hotovo"):
        raise ValueError("Neplatný nový stav. Povolené: 'Probíhá', 'Hotovo'")

    sql = "UPDATE ukoly SET stav = %s WHERE id = %s"
    cursor = conn.cursor()
    cursor.execute(sql, (new_status, task_id))
    conn.commit()
    affected = cursor.rowcount
    cursor.close()
    return affected > 0

def delete_task(conn, task_id):
    sql = "DELETE FROM ukoly WHERE id = %s"
    cursor = conn.cursor()
    cursor.execute(sql, (task_id,))
    conn.commit()
    affected = cursor.rowcount
    cursor.close()
    return affected > 0

# -------------------------
# Interaktivní wrappery (input/print)
# -------------------------

def hlavni_menu(conn=None):
    conn = conn or pripojeni_db()
    if conn is None:
        print("Nelze se připojit k databázi.")
        return
    vytvoreni_tabulky(conn)

    while True:
        print("\nSprávce úkolu – hlavní menu")
        print("1. Přidat úkol")
        print("2. Zobrazit úkoly")
        print("3. Aktualizovat úkol")
        print("4. Odstranit úkol")
        print("5. Ukončit program")

        volba = input("Vyberte možnost (1-5): ").strip()

        if volba == '1':
            pridat_ukol(conn)
        elif volba == '2':
            zobrazit_ukoly(conn)
        elif volba == '3':
            aktualizovat_ukol(conn)
        elif volba == '4':
            odstranit_ukol(conn)
        elif volba == '5':
            print("Konec programu.")
            break
        else:
            print("Neplatná volba, zkuste to znovu.")

def pridat_ukol(conn):
    while True:
        nazev = input("Zadejte název úkolu: ").strip()
        if not nazev:
            print("Název úkolu nemůže být prázdný.")
            continue
        popis = input("Zadejte popis úkolu: ").strip()
        if not popis:
            print("Popis úkolu nemůže být prázdný.")
            continue
        try:
            task_id = add_task(conn, nazev, popis)
            print(f"Úkol '{nazev}' byl přidán s ID {task_id}.")
            break
        except Exception as e:
            print(f"Chyba při přidávání úkolu: {e}")

def zobrazit_ukoly(conn):
    tasks = get_tasks(conn)
    if not tasks:
        print("Seznam úkolů je prázdný (nebo žádné úkoly se zvolenými stavy).")
        return
    print("\nSeznam úkolů:")
    for t in tasks:
        print(f"{t['id']}. {t['nazev']} - {t['popis']} (stav: {t['stav']})")

def aktualizovat_ukol(conn):
    all_tasks = get_all_tasks(conn)
    if not all_tasks:
        print("Seznam úkolů je prázdný.")
        return
    print("\nSeznam všech úkolů:")
    for t in all_tasks:
        print(f"{t['id']}. {t['nazev']} (stav: {t['stav']})")

    while True:
        cislo = input("Zadejte ID úkolu, který chcete aktualizovat: ").strip()
        if not cislo.isdigit():
            print("Neplatný vstup, zadejte číslo ID.")
            continue
        task_id = int(cislo)
        new_state = input("Zadejte nový stav ('Probíhá' nebo 'Hotovo'): ").strip()
        try:
            ok = update_task_status(conn, task_id, new_state)
            if ok:
                print("Stav úkolu byl aktualizován.")
            else:
                print("Úkol s daným ID neexistuje.")
            break
        except ValueError as ve:
            print(ve)

def odstranit_ukol(conn):
    all_tasks = get_all_tasks(conn)
    if not all_tasks:
        print("Seznam úkolů je prázdný.")
        return
    print("\nSeznam všech úkolů:")
    for t in all_tasks:
        print(f"{t['id']}. {t['nazev']} (stav: {t['stav']})")

    while True:
        cislo = input("Zadejte ID úkolu, který chcete odstranit: ").strip()
        if not cislo.isdigit():
            print("Neplatný vstup, zadejte číslo ID.")
            continue
        task_id = int(cislo)
        ok = delete_task(conn, task_id)
        if ok:
            print("Úkol byl odstraněn.")
        else:
            print("Úkol s daným ID neexistuje.")
        break

# -------------------------
# Vytvoření tabulky
# -------------------------

def vytvoreni_tabulky(conn):
    """Vytvoří tabulku ukoly, pokud neexistuje."""
    sql = (
        "CREATE TABLE IF NOT EXISTS ukoly ("
        "id INT AUTO_INCREMENT PRIMARY KEY,"
        "nazev VARCHAR(255) NOT NULL,"
        "popis TEXT NOT NULL,"
        "stav VARCHAR(20) NOT NULL DEFAULT 'Nezahájeno',"
        "datum_vytvoreni DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP"
        ") ENGINE=InnoDB;"
    )
    cursor = conn.cursor()
    cursor.execute(sql)
    conn.commit()
    cursor.close()

# -------------------------
# Spuštění programu
# -------------------------
if __name__ == '__main__':
    conn = pripojeni_db()
    if conn:
        vytvoreni_tabulky(conn)
        hlavni_menu(conn)
        conn.close()
