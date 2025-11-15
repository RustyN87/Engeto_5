# 🧭 Projekt 5 – Task Manager (MySQL)

**Autor:** Radim Novotný  
📧 r.novotny@centrum.cz  
Engeto Python Akademie – Projekt 5

Tento projekt je součástí **Engeto Python Akademie**. Jedná se o **vylepšenou verzi Správce úkolů**, která využívá **MySQL databázi** místo souborů či paměti.

---

## 🗂️ Co projekt umí

Aplikace umožňuje:
- Přidávat nové úkoly  
- Zobrazovat seznam úkolů podle stavu  
- Aktualizovat stav úkolu („Probíhá“, „Hotovo“)  
- Odstraňovat úkoly  
- Ukládat data do tabulky `ukoly` v MySQL databázi  

Všechny databázové operace jsou implementovány pomocí knihovny **`mysql.connector`**.

---

## 🧩 Struktura projektu

| Soubor | Popis |
|--------|-------|
| `task_manager_mysql.py` | Hlavní program – správa úkolů přes MySQL |
| `db.py` | Funkce pro připojení k databázi MySQL |
| `test_task_manager_mysql.py` | Automatické testy funkcí pomocí `pytest` |
| `README.md` | Tento dokument – návod a informace o projektu |

---

## 🧩 Struktura databáze

Tabulka `ukoly` se vytvoří automaticky při spuštění programu, pokud ještě neexistuje:

| Sloupec | Typ | Popis |
|----------|------|--------|
| `id` | INT AUTO_INCREMENT PRIMARY KEY | ID úkolu |
| `nazev` | VARCHAR(255) | Název úkolu |
| `popis` | TEXT | Popis úkolu |
| `stav` | VARCHAR(20) | Stav úkolu („Nezahájeno“, „Probíhá“, „Hotovo") |
| `datum_vytvoreni` | DATETIME | Datum a čas vytvoření úkolu |

---

## 🧠 Nastavení připojení k databázi

Program používá **proměnné prostředí** pro přihlášení do databáze:

| Proměnná | Význam | Příklad |
|-----------|--------|---------|
| `MYSQL_HOST` | adresa serveru | localhost |
| `MYSQL_USER` | uživatelské jméno | root |
| `MYSQL_PASSWORD` | heslo k databázi | (nastavíte sami) |
| `MYSQL_DATABASE` | název databáze | task_manager |

### 🪟 Windows – příklad:
```powershell
set MYSQL_HOST=localhost
set MYSQL_USER=root
set MYSQL_PASSWORD=MojeHeslo123
set MYSQL_DATABASE=task_manager
```

### 🐧 Linux / macOS – příklad:
```bash
export MYSQL_HOST=localhost
export MYSQL_USER=root
export MYSQL_PASSWORD=MojeHeslo123
export MYSQL_DATABASE=task_manager
```

---

## ▶️ Spuštění aplikace

1. Spusťte MySQL server.  
2. Nastavte proměnné prostředí podle výše uvedeného návodu.  
3. Spusťte hlavní soubor:
```bash
python task_manager_mysql.py
```

---

## 🧪 Testování

Testy jsou ve `test_task_manager_mysql.py`:
```bash
python -m pytest -v
```
Pokud je vše správně, testy projdou:
```
9 passed in 0.33s
```

---

## 🧰 Použité knihovny

- `mysql-connector-python`  
- `pytest`  
- `os`, `datetime`

Instalace balíčků:
```bash
pip install mysql-connector-python pytest
```

---

## 💬 Poznámky

- Projekt **neobsahuje citlivé údaje**. Heslo si nastavuje každý uživatel lokálně.  
- Funkce jsou oddělené (CRUD logika vs. rozhraní) pro snadnou testovatelnost.

---

✅ **Projekt splňuje požadavky Engeto:**
- oddělení logiky a uživatelského rozhraní  
- použití MySQL databáze  
- testovatelnost pomocí `pytest`  
- kvalitní dokumentace (README.md)