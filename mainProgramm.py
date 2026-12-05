from PySide6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem, QSystemTrayIcon, QDialog
from PySide6.QtWidgets import QMessageBox, QFileDialog, QWidget, QVBoxLayout, QInputDialog, QFontDialog
from PySide6.QtGui import QIcon
from PySide6.QtCore import QTimer
from NewDesign import Ui_MainWindow
from LogDesign import Ui_Dialog
from DataBase import DataBase
import sys
import csv
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from datetime import datetime
import pandas as pd

class WindowApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("Трекер финансов") 
        self.ui.lineEdit.clear()
        self.log = LogFiles()
        self.db = DataBase()
        self.db.init_db()
        self.tray = QSystemTrayIcon(QIcon("8701452.png"), self)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.check)
        self.timer.start(60000)
        self.funck_buttons()
        self.upd()
        self.balance_upd()
    def addLogs(self):
       self.log.show()
       self.log.addLog("Логи были открыты...")
    def funck_buttons(self):
        self.ui.AddToTabl.triggered.connect(self.ad)
        self.ui.action_2.triggered.connect(self.sav)
        self.ui.action_3.triggered.connect(self.opn)
        self.ui.Delc.triggered.connect(self.Delc)
        self.ui.action.triggered.connect(self.Shows)
        self.ui.About.triggered.connect(self.AboutPr)
        self.ui.Graphs.triggered.connect(self.LineyGr)
        self.ui.action_4.triggered.connect(self.ShowSatictck)
        self.ui.tema.triggered.connect(self.Regange)
        self.ui.action_5.triggered.connect(self.TextOts)
        self.ui.Font.triggered.connect(self.FontCh)
        self.ui.temaSvet.triggered.connect(self.Svet)
        self.ui.action_6.triggered.connect(self.DeleteALL)
        self.ui.action_exel.triggered.connect(self.savexs)
        self.ui.action_exel_4.triggered.connect(self.opnxl)
        self.ui.action_8.triggered.connect(self.upd)
        self.ui.action_9.triggered.connect(self.balance_upd)
        self.ui.action_11.triggered.connect(self.addLogs)
        self.ui.action_10.triggered.connect(self.sortTable)
        self.ui.TableOfNAmes.setToolTip("Таблица расходов...")
        self.ui.comboBox.setToolTip("Выбор категории...")
        self.ui.lineEdit.setToolTip("Написание суммы...")
        self.ui.typeInp.setToolTip("Выбор типа (доход/расход)")
        self.ui.DateInp.setToolTip("Выбор и настройка даты")
        self.ui.About.setToolTip("Посмотреть данные << О программе >>")
        self.ui.action_10.setToolTip("Отсортировать таблицу для более легкого ее разбора.")
        self.ui.action_11.setToolTip("Показание всех последних действий этой ссесии")
        self.ui.action_6.setToolTip("Удаление всей таблицы")
        self.ui.action_exel.setToolTip("Сохранение данных в excel таблицу")
        self.ui.action_exel_4.setToolTip("Открытие данных из excel таблицы")
        self.ui.Font.setToolTip("Сменить шрифт для всей программы")
        self.ui.tema.setToolTip("Сменить на темную тему приложение")
        self.ui.temaSvet.setToolTip("Сменить на светлую тему приложение")
        self.ui.Delc.setToolTip("Удаление выбранной строки")
        self.ui.action_2.setToolTip("Сохранение в txt файл.")
        self.ui.action_3.setToolTip("Открытие из txt файла")
        self.ui.action_9.setToolTip("Обновление баланса приложения.")
        self.ui.action_8.setToolTip("Обновление таблицы.")
    def ad(self):
        danger = False
        dat = self.ui.DateInp.date().toString('yyyy-MM-dd')
        amoun = self.ui.lineEdit.text()
        category = self.ui.comboBox.currentText()
        types = self.ui.typeInp.currentText()
        if not dat or not amoun or not types or not category or float(amoun) < 0.0:
            QMessageBox.warning(self,"Ошибка", "Вы что-то не ввели! Или ввели отрицательно число!")
            danger = True
        try:
          floatAmoun= float(amoun)
        except Exception as e:
            QMessageBox.warning(self, "Ошибка", "Вы не ввели сумму цифрой!")
            danger = True
        if danger == False:   
          self.db.add(dat,category, floatAmoun, types)
          self.ui.lineEdit.clear()
          self.balance_upd()
          self.upd()
        self.log.addLog("Эллемент был добавлен в таблицу...")      
    def upd(self):
        row = self.ui.TableOfNAmes.rowCount()
        spisok = self.db.gets()
        self.ui.TableOfNAmes.setRowCount(0)
        for i,row in enumerate(spisok):
            self.ui.TableOfNAmes.insertRow(i)
            for c, v in enumerate(row[1:]):
                self.ui.TableOfNAmes.setItem(i, c, QTableWidgetItem(str(v)))
        self.log.addLog("Таблица была обновлена...")
    def Loadbal(self):
       self.bud = self.db.Budget()
       self.ui.MoneyLabel.setText(f"Ваш текущий бюджет {self.bud} руб")
    def balance_upd(self):
      bal = self.db.bal()
      self.ui.MoneyLabel.setText(f"Подсчет доходов и расходов: {bal}")
      if bal > 1000:
         self.ui.MoneyLabel.setStyleSheet("color: green;")
      elif bal > 100 and self.bud < 1000:
         self.ui.MoneyLabel.setStyleSheet("color: yellow;")
      elif bal < 100:
         self.ui.MoneyLabel.setStyleSheet("color: red;")
      elif bal <= 0:
         QMessageBox.information(self, "Информация", "Вы потратили больше чем заработали!")
         bal = 0 
      self.log.addLog("Баланс был обновлен...")
    def sav(self):
     try:
        spisok = self.db.gets()
        file , _ = QFileDialog.getSaveFileName(self, "Сохранить таблицу в txt", "", "Текстовые файлы (*.txt);;Все файлы (*.*)")
        with open (file, "w", encoding='UTF-8') as file:
            wr = csv.writer(file, delimiter=";")
            wr.writerow(["Дата", "Категория", "Сумма", "Тип", "Бюджет"])
            for row in spisok:
                wr.writerow(row[1:])
            QMessageBox.information(self, "Успешно", "Успешно сохранено.")
            self.log.addLog("Таблица была сохранена в txt...")
     except Exception as e:
        QMessageBox.warning(self, "Ошибка", "Сохранить не удалось.")
        return
    def DeleteALL(self):
       ref = QMessageBox.question(self, "Очищение базы данных", "Вы точно хотите очистить все входные данные?")
       if ref == QMessageBox.StandardButton.Yes:
          self.db.DeletAll()
          self.upd()
          self.balance_upd()
          QMessageBox.information(self, "Информация об очистке", "Все было очищено...")
          self.log.addLog("Все было удалено...")
       else:
          QMessageBox.information(self, "Информация", "Вы отказались от очистки данных.")
          return
    def opn(self):
      try:
       reply = QMessageBox.question(self, "Открытие файла", "После открытия таблица очистится, вы точно хотите ее открыть?")
       if reply == QMessageBox.StandardButton.Yes:
        file , _ = QFileDialog.getOpenFileName(self, "Сохранить таблицу в txt", "", "Текстовые файлы (*.txt);;Все файлы (*.*)")
        with open (file, "r", encoding='UTF-8') as file:
            self.db.DeletAll()
            self.upd()
            wr = csv.reader(file, delimiter=";")
            next(wr)
            for row in wr:
               if not row:
                   continue
               self.db.add(row[0], row[1], float(row[2]), row[3], float(row[4]))
               self.upd()
               self.balance_upd()
            QMessageBox.information(self, "Успешно", "Вы успешно открыли файл!")
            self.log.addLog("Таблица из txt была открыта...")
       else:
          QMessageBox.information(self, "Информация", "Вы отказались от открытия файла.")
      except Exception as e:
         QMessageBox.warning(self, "Ошибка", "Открыть не удалось")
         return
    def savexs(self):
      try:
        gets = self.db.gets()
        pand = pd.DataFrame(gets)
        file, _ = QFileDialog.getSaveFileName(self, "Сохранить в exel", "", "Excel файлы (*.xlsx);;Все файлы (*.*)")
        if not file:
           QMessageBox.warning(self, "Ошибка", "Файла не сущевствует!")
           return
        pand.to_excel(file, index=False)
        QMessageBox.information(self, "Успешно", "Вы успешно сохранили файл в exel")
        self.log.addLog("Таблица была сохранена в excel...")
      except Exception as e:
         QMessageBox.warning(self, "Ошибка", "Что-то пошло не так...")
         return
    def opnxl(self): 
      try:
         file , _ = QFileDialog.getOpenFileName(self, "Открыть из exel", "", "Excel файлы (*.xlsx);;Все файлы (*.*)")
         if not file:
             QMessageBox.warning(self, "Ошибка", "Файл не выбран или он поврежден")
             return
         df = pd.read_excel(file, index_col=0)
         rep = QMessageBox.question(self, "Вопрос", "После открытия таблица очистится, вы точно хотите ее открыть?")
         if rep == QMessageBox.StandardButton.Yes:
            self.db.DeletAll()
            self.upd()
            for i, row in df.iterrows():
               self.db.add(str(row[1]), str(row[2]), float(row[3]), str(row[4]), float(row[5]))
            self.upd()
            self.balance_upd()
            QMessageBox.information(self, "Успешно", "Вы успешно открыли файл из exel")
            self.log.addLog("Таблица из excel была открыта.")
         else:
            QMessageBox.information(self, "Информация", "Вы отказались от открытия файла.")
            return
      except Exception as e:
        QMessageBox.warning(self, "Ошибка", "Что-то пошло не так...")
        return
    def ShowSatictck(self):
       self.sh = ShowStat()
       self.sh.show()
    def Regange(self):
          self.ui.TableOfNAmes.setStyleSheet('''
            QTableWidget {
               background-color: #2b2b2b;
               color: white;
            }
            QHeaderView::section {
               background-color: #2b2b2b;
               color: white;
               border: 1px solid #555;
            }
            QTableWidget::item {
               background-color: #2b2b2b;
               color: white;
            }
            ''')
          self.ui.centralwidget.setStyleSheet("background-color: rgb(13, 13, 13);")
          self.ui.comboBox.setStyleSheet("color: white; background-color: rgb(77, 77, 77);")
          self.ui.typeInp.setStyleSheet("color: white; background-color: rgb(77, 77, 77);")
          self.ui.labelOfNameOfStolbs.setStyleSheet("color: white;")
          self.ui.MoneyLabel.setStyleSheet("color: white;")
          self.ui.DateInp.setStyleSheet("color: white; background-color: rgb(77, 77 ,77);")
          self.ui.lineEdit.setStyleSheet("color: white; background-color: rgb(77,77,77);")
          self.log.addLog("Тема была сменена на темную.")
    def Svet(self):
          self.ui.TableOfNAmes.setStyleSheet("color: black; background-color: white;")
          self.ui.centralwidget.setStyleSheet("background-color: white;")
          self.ui.comboBox.setStyleSheet("color: black; background-color: white;")
          self.ui.typeInp.setStyleSheet("color: black; background-color: white;")
          self.ui.labelOfNameOfStolbs.setStyleSheet("color: black;")
          self.ui.MoneyLabel.setStyleSheet("color: black;")
          self.ui.DateInp.setStyleSheet("color: black; background-color: white;")
          self.ui.lineEdit.setStyleSheet("color: black; background-color: white;")
          self.log.addLog("Тема была сменена на белую.")
    def TextOts(self):
       inc = self.db.Sum()
       Ras = self.db.Ras()
       balance = self.db.bal()
       sp = self.db.Dann()
       QMessageBox.information(self, "Статистика" ,f"Статистика: \nВсего доходов: {inc}\nВсего расходов: {Ras}\nБаланс: {balance}\nКоличество записей: {sp}")
       self.log.addLog("Статистика была вызвана...")
    def FontCh(self):
      font, ok = QFontDialog.getFont(self)
      if font:
         self.setFont(ok)
         self.log.addLog("Шрифт был поменян...")
    def check(self):
       now = datetime.now()
       if now.hour == 20 and now.minute == 0:
         self.tray.showMessage("Менеджер финансов", "Пора внести траты за сегодня!", QSystemTrayIcon.Information, 3000)
         self.tray.show()
    def Delc(self):
       row = self.ui.TableOfNAmes.currentRow()
       if row == -1:
          QMessageBox.warning(self, "Ошибка", "Вы ничего не выбрали!")
          return  
       spis = self.db.gets()
       if row == len(spis):
          QMessageBox.warning(self, "Ошибка", "Объекта не сущевствует!")
          return
       trans = spis[row][0]
       self.db.sys32(trans)
       self.upd()
       self.balance_upd()
       self.log.addLog("Запись была удалена...")
    def sortTable(self):
       self.ui.TableOfNAmes.setSortingEnabled(True)
       QMessageBox.information(self, "Информация", "Все было отсортировано.")
    def Shows(self):
       self.gr = Graph()
       self.gr.show()
    def LineyGr(self):
       self.l = LineyniGraph()
       self.l.show()
    def AboutPr(self):
      QMessageBox.information(self, "О программе", "Менеджер финансов\nversion 1.0\nГений на разрабе: MrPotter")
      self.log.addLog("Функция << О программе >> была вызвана..")
class Graph(QWidget):
   def __init__(self):
      super().__init__()
      self.setWindowTitle("График расходов")
      self.resize(450, 450)
      self.db = DataBase()
      self.figa = Figure() 
      self.can = FigureCanvasQTAgg(self.figa)
      lay = QVBoxLayout(self)
      lay.addWidget(self.can)
      self.setLayout(lay)
      self.drowDiagramm()
   def drowDiagramm(self):
      spilsa = self.db.gets()
      self.figa.clear()
      self.ax = self.figa.add_subplot()
      data = {}
      for row in spilsa:
         if row[4] == "Расход":
            category = row[2]
            amount = row[3]
            if category in data:
                data[category] += amount
            elif category not in data:
                data[category] = amount
      if not data:
           QMessageBox.warning(self, "Ошибка", "Кажется вам нечего записывать")
           return
      cat = list(data.keys())
      amoun = list(data.values())
      self.ax.pie(amoun, labels=cat)
      self.can.draw()
      self.log = LogFiles()
      self.log.addLog("Диаграмма процентов была построена...")
class LineyniGraph(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Линейный график...")
        self.resize(450,450)
        self.db = DataBase()
        self.figa = Figure() 
        self.can = FigureCanvasQTAgg(self.figa)
        lay = QVBoxLayout(self)
        lay.addWidget(self.can)
        self.setLayout(lay)
        self.Showd()
    def Showd(self):
       spis =  self.db.gets()
       data = {}
       self.figa.clear()
       self.ax = self.figa.add_subplot()
       for row in spis:
          if row[4] == "Расход":
             Date = row[1]
             amoun = row[3]
             if Date in data:
               data[Date] += amoun
             if Date not in data:
                data[Date] = amoun
       if not data:
          QMessageBox.warning(self, "Ошибка", "Не удается построить график")
          return
       sortLis = dict(sorted(data.items()))
       da = list(sortLis.keys()) 
       am = list(sortLis.values())
       self.ax.plot(da, am, color="green")
       self.can.draw()
       self.log = LogFiles()
       self.log.addLog("Линейный график был построен...")
class ShowStat(QWidget):
   def __init__(self):
      super().__init__()
      self.setWindowTitle("Графическая статистика трат...")
      self.resize(400, 400)
      self.db = DataBase()
      self.figa = Figure()
      self.can = FigureCanvasQTAgg(self.figa)
      lay = QVBoxLayout(self)
      lay.addWidget(self.can)
      self.setLayout(lay)
      self.FunckShow()
   def FunckShow(self):
      spilsa = self.db.gets()
      self.figa.clear()
      self.ax = self.figa.add_subplot()
      data = {}
      for row in spilsa:
         if row[4] == "Расход":
            category = row[2]
            amount = row[3]
            if category in data:
                data[category] += amount
            elif category not in data:
                data[category] = amount
      if not data:
           QMessageBox.warning(self, "Ошибка", "Кажется вам нечего записывать")
           return
      cat = list(data.keys())
      amoun = list(data.values())
      self.ax.pie(amoun, labels=cat, autopct="%1.0f%%")
      self.can.draw()
      self.log = LogFiles()
      self.log.addLog("График процентов был построен...")
class LogFiles(QDialog):
   def __init__(self):
      super().__init__()
      self.ui = Ui_Dialog()
      self.ui.setupUi(self)
      self.setWindowTitle("Логи...")
      self.ui.pushButton.clicked.connect(self.deleteAllLogs)
   def addLog(self, t):
       self.ui.textEdit.append(t)
   def deleteAllLogs(self):
       self.ui.textEdit.clear()
if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = WindowApp()
    win.show()
    sys.exit(app.exec()) 