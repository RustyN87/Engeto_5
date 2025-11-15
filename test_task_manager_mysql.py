# test_task_manager_mysql.py
import pytest
from task_manager_mysql import (
    pripojeni_db,
    vytvoreni_tabulky,
    add_task,
    get_tasks,
    get_all_tasks,
    update_task_status,
    delete_task
)

# -------------------------
# Fixture pro testovací DB
# -------------------------
@pytest.fixture(scope="module")
def conn():
    """Připojení k testovací DB a příprava tabulky pro testy."""
    # Připojení přes proměnné prostředí (MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE)
    connection = pripojeni_db()  # jen takto, config se už nepředává
    assert connection is not None, "Nelze se připojit k testovací DB"
    vytvoreni_tabulky(connection)
    yield connection
    connection.close()

# -------------------------
# Přidání úkolu
# -------------------------
def test_add_task_positive(conn):
    task_id = add_task(conn, "Test úkol", "Popis testu")
    assert task_id is not None
    # Úklid
    delete_task(conn, task_id)

def test_add_task_negative_empty_name(conn):
    with pytest.raises(ValueError):
        add_task(conn, "", "Popis")

def test_add_task_negative_empty_description(conn):
    with pytest.raises(ValueError):
        add_task(conn, "Název", "")

# -------------------------
# Zobrazení úkolů
# -------------------------
def test_get_tasks_positive(conn):
    task_id = add_task(conn, "Zobraz test", "Popis")
    tasks = get_tasks(conn)
    assert isinstance(tasks, list)
    assert any(t["id"] == task_id for t in tasks)
    delete_task(conn, task_id)

# -------------------------
# Aktualizace úkolu
# -------------------------
def test_update_task_status_positive(conn):
    task_id = add_task(conn, "Update test", "Popis")
    updated = update_task_status(conn, task_id, "Hotovo")
    assert updated
    # kontrola
    all_tasks = get_all_tasks(conn)
    task = next((t for t in all_tasks if t["id"] == task_id), None)
    assert task is not None and task["stav"] == "Hotovo"
    delete_task(conn, task_id)

def test_update_task_status_negative_invalid_status(conn):
    task_id = add_task(conn, "Update neg", "Popis")
    with pytest.raises(ValueError):
        update_task_status(conn, task_id, "Neexistuje")
    delete_task(conn, task_id)

def test_update_task_status_negative_invalid_id(conn):
    updated = update_task_status(conn, 999999, "Hotovo")
    assert not updated

# -------------------------
# Odstranění úkolu
# -------------------------
def test_delete_task_positive(conn):
    task_id = add_task(conn, "Delete test", "Popis")
    deleted = delete_task(conn, task_id)
    assert deleted

def test_delete_task_negative(conn):
    deleted = delete_task(conn, 999999)  # neexistující ID
    assert not deleted
