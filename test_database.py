from DataBase import DataBase
from mainProgramm import Ui_MainWindow
import pytest
### govnotest bruh :D

@pytest.fixture
def db(tmp_path):
    dbf = tmp_path / "test_finance.db"
    db = DataBase(str(dbf))
    db.init_db()
    yield db
def test_add(db):
    db.add("2023-01-02", "Food", 500.0, "Расход")
    row = db.gets()
    assert len(row) == 1
    assert row[0][1] == "2023-01-02"
    assert row[0][2] == "Food"
    assert row[0][3] == 500.0
def test_bal(db):
    db.add("2023-01-02", "Food", 500, "Расход")
    db.add("2023-01-02", "Food", 1000, "Доход")
    balan = db.bal()
    assert balan == 500
def test_Dan(db):
    db.add("2023-01-02", "Food", 500, "Расход")
    db.add("2023-01-02", "Cloth", 500, "Расход")
    db.add("2023-01-02", "Food", 1000, "Доход")
    dan = db.Dann()
    assert dan == 3
def test_Su(db):
    db.add("2023-01-02", "Food", 500, "Доход")
    db.add("2023-01-02", "Food", 200, "Расход")
    sua = db.Sum()
    assert sua == 500
def test_ras(db):
    db.add("2023-01-02", "Food", 500, "Доход")
    db.add("2023-01-02", "Food", 200, "Расход")
    ra = db.Ras()
    assert ra == 200
def test_deleteAll(db):
    db.add("2023-01-02", "Food", 500, "Доход")
    db.add("2023-01-02", "Food", 200, "Расход")
    db.DeletAll()
    row = db.gets()
    assert len(row) == 0
def test_sys(db):
    db.add("2023-01-02", "Food", 500, "Доход")
    db.add("2023-01-02", "Food", 200, "Расход")
    row = db.gets()
    tr_id = row[0][0]
    sys = db.sys32(tr_id)
    upd_r = db.gets()
    assert len(upd_r) == 1
def test_opencsv(): 
    pass
def test_savecsv():
    pass
def test_savexll():
    pass
def test_openexel():
    pass
def test_testOfAll(db):
   with pytest.raises(ValueError):
       db.add("", "", 0, "", budget=None)