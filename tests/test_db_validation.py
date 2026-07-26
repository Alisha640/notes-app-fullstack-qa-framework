import pytest
import allure

@pytest.mark.db
@allure.title("Validation of Note Insertion into Database")
@allure.severity(allure.severity_level.NORMAL)
def test_insert_note_exists(db_connection):
    cursor = db_connection.cursor() #demanding cursor by conn to execute the commands
    cursor.execute("INSERT INTO notes (id, title, completed) VALUES (?,?,?)",
    ("note1", "first note", False))
    db_connection.commit() #conn.commit() saves the changes otherwise they're treated as pending
    cursor.execute("SELECT title, completed FROM notes WHERE id = ?",
    ("note1",))
    row = cursor.fetchone() #fetchone() retrieves the row
    assert row is not None
    assert row[0] == "first note"
    assert row[1] == 0 #Sqlite represents False as 0 and True as 1

@pytest.mark.db
@allure.title("Validation of Note_updation and its persistence in Database")
@allure.severity(allure.severity_level.NORMAL)
def test_note_updation_persists(db_connection):
    cursor = db_connection.cursor()
    cursor.execute("INSERT INTO notes (id, title, completed) VALUES (?,?,?)",
    ("note2", "second note", False))
    db_connection.commit()
    cursor.execute("UPDATE notes SET completed = ? WHERE id = ?",
    (True, "note2"))
    db_connection.commit()
    cursor.execute("SELECT completed FROM notes WHERE id = ?",
    ("note2",))
    row = cursor.fetchone()
    assert row[0] == 1

@pytest.mark.db
@allure.title("Validation of Note Deletion in Database")
@allure.severity(allure.severity_level.NORMAL)
def test_note_deletion(db_connection):
    cursor = db_connection.cursor()
    cursor.execute("INSERT INTO notes (id, title, completed) VALUES (?,?,?)",
    ("note3", "third note", True))
    db_connection.commit()
    cursor.execute("DELETE FROM notes WHERE id = ?",
    ("note3",))
    db_connection.commit()
    cursor.execute("SELECT * FROM notes WHERE id = ?",
    ("note3",))
    # * is SQL syntax meaning 'all columns', previously we were fetching specific ones
    row = cursor.fetchone()
    assert row is None