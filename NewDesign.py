# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Finance1_0Des.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDateTimeEdit, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QMenu, QMenuBar, QSizePolicy, QStatusBar,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(749, 493)
        self.action_2 = QAction(MainWindow)
        self.action_2.setObjectName(u"action_2")
        self.action_3 = QAction(MainWindow)
        self.action_3.setObjectName(u"action_3")
        self.Delc = QAction(MainWindow)
        self.Delc.setObjectName(u"Delc")
        self.Graph = QAction(MainWindow)
        self.Graph.setObjectName(u"Graph")
        self.ShowGraph = QAction(MainWindow)
        self.ShowGraph.setObjectName(u"ShowGraph")
        self.action = QAction(MainWindow)
        self.action.setObjectName(u"action")
        self.About = QAction(MainWindow)
        self.About.setObjectName(u"About")
        self.Graphs = QAction(MainWindow)
        self.Graphs.setObjectName(u"Graphs")
        self.AddToTabl = QAction(MainWindow)
        self.AddToTabl.setObjectName(u"AddToTabl")
        self.action_4 = QAction(MainWindow)
        self.action_4.setObjectName(u"action_4")
        self.action_5 = QAction(MainWindow)
        self.action_5.setObjectName(u"action_5")
        self.tema = QAction(MainWindow)
        self.tema.setObjectName(u"tema")
        self.Font = QAction(MainWindow)
        self.Font.setObjectName(u"Font")
        self.temaSvet = QAction(MainWindow)
        self.temaSvet.setObjectName(u"temaSvet")
        self.action_6 = QAction(MainWindow)
        self.action_6.setObjectName(u"action_6")
        self.action_exel = QAction(MainWindow)
        self.action_exel.setObjectName(u"action_exel")
        self.action_7 = QAction(MainWindow)
        self.action_7.setObjectName(u"action_7")
        self.action_exel_3 = QAction(MainWindow)
        self.action_exel_3.setObjectName(u"action_exel_3")
        self.action_exel_4 = QAction(MainWindow)
        self.action_exel_4.setObjectName(u"action_exel_4")
        self.action_8 = QAction(MainWindow)
        self.action_8.setObjectName(u"action_8")
        self.action_9 = QAction(MainWindow)
        self.action_9.setObjectName(u"action_9")
        self.action_11 = QAction(MainWindow)
        self.action_11.setObjectName(u"action_11")
        self.action_10 = QAction(MainWindow)
        self.action_10.setObjectName(u"action_10")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.layoutWidget = QWidget(self.centralwidget)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(0, 0, 741, 451))
        self.verticalLayout_4 = QVBoxLayout(self.layoutWidget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.labelOfNameOfStolbs = QLabel(self.layoutWidget)
        self.labelOfNameOfStolbs.setObjectName(u"labelOfNameOfStolbs")
        self.labelOfNameOfStolbs.setStyleSheet(u"font: italic 12pt \"Lucida Fax\";\n"
"color: black;\n"
"qproperty-alignment: AlignCenter;")

        self.verticalLayout.addWidget(self.labelOfNameOfStolbs)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.DateInp = QDateTimeEdit(self.layoutWidget)
        self.DateInp.setObjectName(u"DateInp")

        self.horizontalLayout.addWidget(self.DateInp)

        self.comboBox = QComboBox(self.layoutWidget)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setMinimumSize(QSize(0, 22))
        self.comboBox.setMaximumSize(QSize(69, 16777215))

        self.horizontalLayout.addWidget(self.comboBox)

        self.lineEdit = QLineEdit(self.layoutWidget)
        self.lineEdit.setObjectName(u"lineEdit")

        self.horizontalLayout.addWidget(self.lineEdit)

        self.typeInp = QComboBox(self.layoutWidget)
        self.typeInp.addItem("")
        self.typeInp.addItem("")
        self.typeInp.setObjectName(u"typeInp")

        self.horizontalLayout.addWidget(self.typeInp)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.verticalLayout_2.addLayout(self.verticalLayout)


        self.verticalLayout_3.addLayout(self.verticalLayout_2)

        self.TableOfNAmes = QTableWidget(self.layoutWidget)
        if (self.TableOfNAmes.columnCount() < 4):
            self.TableOfNAmes.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.TableOfNAmes.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.TableOfNAmes.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.TableOfNAmes.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.TableOfNAmes.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.TableOfNAmes.setObjectName(u"TableOfNAmes")
        self.TableOfNAmes.setStyleSheet(u"color: rgb(0, 0, 0);")
        self.TableOfNAmes.setAlternatingRowColors(True)

        self.verticalLayout_3.addWidget(self.TableOfNAmes)


        self.verticalLayout_4.addLayout(self.verticalLayout_3)

        self.MoneyLabel = QLabel(self.layoutWidget)
        self.MoneyLabel.setObjectName(u"MoneyLabel")
        self.MoneyLabel.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font: 12pt \"Poor Richard\";\n"
"color: rgb(0, 0, 0);")

        self.verticalLayout_4.addWidget(self.MoneyLabel)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.menuBar = QMenuBar(MainWindow)
        self.menuBar.setObjectName(u"menuBar")
        self.menuBar.setGeometry(QRect(0, 0, 749, 22))
        self.menu = QMenu(self.menuBar)
        self.menu.setObjectName(u"menu")
        self.menu_2 = QMenu(self.menuBar)
        self.menu_2.setObjectName(u"menu_2")
        self.menu_3 = QMenu(self.menuBar)
        self.menu_3.setObjectName(u"menu_3")
        self.menu_4 = QMenu(self.menuBar)
        self.menu_4.setObjectName(u"menu_4")
        self.menu_5 = QMenu(self.menuBar)
        self.menu_5.setObjectName(u"menu_5")
        self.menu_6 = QMenu(self.menuBar)
        self.menu_6.setObjectName(u"menu_6")
        MainWindow.setMenuBar(self.menuBar)

        self.menuBar.addAction(self.menu.menuAction())
        self.menuBar.addAction(self.menu_2.menuAction())
        self.menuBar.addAction(self.menu_3.menuAction())
        self.menuBar.addAction(self.menu_6.menuAction())
        self.menuBar.addAction(self.menu_5.menuAction())
        self.menuBar.addAction(self.menu_4.menuAction())
        self.menu.addAction(self.action_2)
        self.menu.addAction(self.action_3)
        self.menu.addSeparator()
        self.menu.addAction(self.action_exel)
        self.menu.addAction(self.action_exel_4)
        self.menu_2.addAction(self.Delc)
        self.menu_2.addAction(self.AddToTabl)
        self.menu_2.addAction(self.action_6)
        self.menu_2.addAction(self.action_8)
        self.menu_2.addAction(self.action_9)
        self.menu_2.addSeparator()
        self.menu_2.addAction(self.action_11)
        self.menu_2.addAction(self.action_10)
        self.menu_3.addAction(self.action)
        self.menu_3.addAction(self.Graphs)
        self.menu_4.addAction(self.About)
        self.menu_5.addAction(self.action_4)
        self.menu_5.addAction(self.action_5)
        self.menu_6.addAction(self.tema)
        self.menu_6.addAction(self.temaSvet)
        self.menu_6.addAction(self.Font)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.action_2.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u043a\u0430\u043a", None))
        self.action_3.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044c ", None))
        self.Delc.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u0441\u0442\u0440\u043e\u043a\u0443", None))
        self.Graph.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u043a\u0430\u0437\u0430\u0442\u044c \u0433\u0440\u0430\u0444\u0438\u043a...", None))
        self.ShowGraph.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u043a\u0430\u0437\u0430\u0442\u044c \u0433\u0440\u0430\u0444\u0438\u043a...", None))
        self.action.setText(QCoreApplication.translate("MainWindow", u"\u0414\u0438\u0430\u0433\u0440\u0430\u043c\u043c\u0430...", None))
        self.About.setText(QCoreApplication.translate("MainWindow", u"\u041e \u043f\u0440\u043e\u0433\u0440\u0430\u043c\u043c\u0435..", None))
        self.Graphs.setText(QCoreApplication.translate("MainWindow", u"\u041b\u0438\u043d\u0435\u0439\u043d\u044b\u0439 \u0433\u0440\u0430\u0444\u0438\u043a...", None))
        self.AddToTabl.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0441\u0442\u0440\u043e\u043a\u0443 \u0432 \u0442\u0430\u0431\u043b\u0438\u0446\u0443", None))
        self.action_4.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u043a\u0430\u0437\u0430\u0442\u044c \u0433\u0440\u0430\u0444\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u043e\u0442\u0441\u0447\u0435\u0442..", None))
        self.action_5.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u043a\u0430\u0437\u0430\u0442\u044c \u0442\u0435\u043a\u0441\u0442\u043e\u0432\u044b\u0439 \u043e\u0442\u0441\u0447\u0435\u0442..", None))
        self.tema.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043c\u0435\u043d\u0438\u0442\u044c \u043d\u0430 \u0442\u0435\u043c\u043d\u0443\u044e \u0442\u0435\u043c\u0443...", None))
        self.Font.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043c\u0435\u043d\u0438\u0442\u044c \u0448\u0440\u0438\u0444\u0442...", None))
        self.temaSvet.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043c\u0435\u043d\u0438\u0442\u044c \u043d\u0430 \u0441\u0432\u0435\u0442\u043b\u0443\u044e \u0442\u0435\u043c\u0443", None))
        self.action_6.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u0432\u0441\u0435", None))
        self.action_exel.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u0432 exel", None))
        self.action_7.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0437\u0440\u0430\u043d\u0438\u0442\u044c \u0432 exel", None))
        self.action_exel_3.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044c \u0438\u0437 exel", None))
        self.action_exel_4.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044c \u0438\u0437 exel", None))
        self.action_8.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0431\u043d\u043e\u0432\u0438\u0442\u044c \u0442\u0430\u0431\u043b\u0438\u0446\u0443", None))
        self.action_9.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0431\u043d\u043e\u0432\u0438\u0442\u044c \u0431\u0430\u043b\u0430\u043d\u0441", None))
        self.action_11.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u043a\u0430\u0437\u0430\u0442\u044c \u043b\u043e\u0433\u0438...", None))
        self.action_10.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u0441\u043e\u0440\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u0442\u0430\u0431\u043b\u0438\u0446\u0443...", None))
        self.labelOfNameOfStolbs.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0436\u0430\u043b\u0443\u0439\u0441\u0442\u0430 \u0437\u0430\u043f\u043e\u043b\u043d\u0438\u0442\u0435 \u043f\u043e\u043b\u044f \u043d\u0438\u0436\u0435....", None))
        self.comboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"Cloth", None))
        self.comboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"Food", None))
        self.comboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"Taxes", None))
        self.comboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"Fuel", None))
        self.comboBox.setItemText(4, QCoreApplication.translate("MainWindow", u"Rent", None))
        self.comboBox.setItemText(5, QCoreApplication.translate("MainWindow", u"Enterneet", None))
        self.comboBox.setItemText(6, QCoreApplication.translate("MainWindow", u"Phone", None))
        self.comboBox.setItemText(7, QCoreApplication.translate("MainWindow", u"Wi-fi", None))

        self.lineEdit.setText(QCoreApplication.translate("MainWindow", u"\u0421\u0443\u043c\u043c\u0430: ", None))
        self.typeInp.setItemText(0, QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0445\u043e\u0434", None))
        self.typeInp.setItemText(1, QCoreApplication.translate("MainWindow", u"\u0420\u0430\u0441\u0445\u043e\u0434", None))

        ___qtablewidgetitem = self.TableOfNAmes.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"\u0414\u0430\u0442\u0430", None))
        ___qtablewidgetitem1 = self.TableOfNAmes.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f", None))
        ___qtablewidgetitem2 = self.TableOfNAmes.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"\u0421\u0443\u043c\u043c\u0430", None))
        ___qtablewidgetitem3 = self.TableOfNAmes.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0445\u043e\u0434(\u0438\u043b\u0438 \u0440\u0430\u0441\u0445\u043e\u0434)", None))
        self.MoneyLabel.setText(QCoreApplication.translate("MainWindow", u"\u0411\u0430\u043b\u0430\u043d\u0441 \u0434\u0435\u043d\u0435\u0433: ", None))
        self.menu.setTitle(QCoreApplication.translate("MainWindow", u"\u0424\u0430\u0439\u043b", None))
        self.menu_2.setTitle(QCoreApplication.translate("MainWindow", u"\u0412\u0438\u0434", None))
        self.menu_3.setTitle(QCoreApplication.translate("MainWindow", u"\u0413\u0440\u0430\u0444\u0438\u043a..", None))
        self.menu_4.setTitle(QCoreApplication.translate("MainWindow", u"\u041e \u043f\u0440\u043e\u0433\u0440\u0430\u043c\u043c\u0435...", None))
        self.menu_5.setTitle(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u0441\u0447\u0435\u0442", None))
        self.menu_6.setTitle(QCoreApplication.translate("MainWindow", u"\u0412\u0438\u0437\u0443\u0430\u043b\u044c\u043d\u044b\u0435 \u043d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438..", None))
    # retranslateUi

