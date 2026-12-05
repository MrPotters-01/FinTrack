import sqlite3

class DataBase():
   def __init__(self, db_name = "finance.db"):
      self.db= db_name
   def init_db(self):
      conn = sqlite3.connect(self.db)
      cursor = conn.cursor()
      cursor.execute('''CREATE TABLE IF NOT EXISTS transactions 
                     (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                      data TEXT, 
                      categories TEXT, 
                      amount REAL, 
                      types TEXT,
                      budget REAL)''')
      conn.commit()
      conn.close()
   def add(self, data, categories, amount, types):
      if not data or not categories or not amount:
         raise ValueError("Not enough") 
      scconn = sqlite3.connect(self.db)
      cursor = scconn.cursor()
      cursor.execute("INSERT INTO transactions (data, categories, amount, types) VALUES (?, ?, ?, ?)", (data, categories, amount, types))
      scconn.commit()
      scconn.close()
   def gets(self):
      scconn = sqlite3.connect(self.db)
      cursor = scconn.cursor()
      cursor.execute("SELECT * FROM transactions")
      data = cursor.fetchall()
      scconn.close()
      return data
   def bal(self):
      scconn = sqlite3.connect(self.db)
      cursor = scconn.cursor()
      cursor.execute("SELECT SUM(amount) FROM transactions WHERE types='Доход'")
      ComeMoney = cursor.fetchone()[0] or 0
      cursor.execute("SELECT SUM(amount) FROM transactions WHERE types='Расход'")
      BackMoney = cursor.fetchone()[0] or 0
      scconn.close()
      return ComeMoney - BackMoney
   def sys32(self, trans): #trans = transgender :D
      con = sqlite3.connect(self.db)
      curs = con.cursor()
      curs.execute("DELETE FROM transactions WHERE ID = ?", (trans,))
      con.commit()
      con.close()
   def Sum(self):
      con = sqlite3.connect(self.db)
      cursor = con.cursor()
      cursor.execute("SELECT SUM(amount) FROM transactions WHERE types='Доход'")
      ComeMoney = cursor.fetchone()[0] or 0
      con.close()
      return ComeMoney
   def Ras(self):
      con = sqlite3.connect(self.db)
      cursor = con.cursor()
      cursor.execute("SELECT SUM(amount) FROM transactions WHERE types='Расход'")
      Back = cursor.fetchone()[0] or 0
      con.close()
      return Back
   def Dann(self):
      con = sqlite3.connect(self.db)
      curs = con.cursor()
      curs.execute("SELECT COUNT(*) FROM transactions")
      Stolb = curs.fetchone()[0] or 0
      con.close()
      return Stolb
   def DeletAll(self):
      con = sqlite3.connect(self.db)
      curs = con.cursor()
      curs.execute("DELETE FROM transactions")
      con.commit()
      con.close()

if __name__ == "__main__":
   app = DataBase()
   app.init_db()
      