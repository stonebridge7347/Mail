# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mail.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setEnabled(True)
        MainWindow.resize(870, 240)
        MainWindow.setStyleSheet(u"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.lineEdit_users = QLineEdit(self.centralwidget)
        self.lineEdit_users.setObjectName(u"lineEdit_users")
        self.lineEdit_users.setGeometry(QRect(10, 10, 341, 21))
        self.lineEdit_ip = QLineEdit(self.centralwidget)
        self.lineEdit_ip.setObjectName(u"lineEdit_ip")
        self.lineEdit_ip.setEnabled(False)
        self.lineEdit_ip.setGeometry(QRect(450, 10, 201, 21))
        self.pushButton_ip = QPushButton(self.centralwidget)
        self.pushButton_ip.setObjectName(u"pushButton_ip")
        self.pushButton_ip.setEnabled(False)
        self.pushButton_ip.setGeometry(QRect(660, 10, 201, 21))
        self.label_fqdn = QLabel(self.centralwidget)
        self.label_fqdn.setObjectName(u"label_fqdn")
        self.label_fqdn.setGeometry(QRect(450, 40, 201, 21))
        self.label_status = QLabel(self.centralwidget)
        self.label_status.setObjectName(u"label_status")
        self.label_status.setGeometry(QRect(660, 40, 201, 21))
        self.pushButton_search = QPushButton(self.centralwidget)
        self.pushButton_search.setObjectName(u"pushButton_search")
        self.pushButton_search.setGeometry(QRect(360, 10, 81, 21))
        self.lineEdit_server = QLineEdit(self.centralwidget)
        self.lineEdit_server.setObjectName(u"lineEdit_server")
        self.lineEdit_server.setEnabled(False)
        self.lineEdit_server.setGeometry(QRect(450, 210, 201, 21))
        self.lineEdit_server.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.pushButton_edit = QPushButton(self.centralwidget)
        self.pushButton_edit.setObjectName(u"pushButton_edit")
        self.pushButton_edit.setEnabled(False)
        self.pushButton_edit.setGeometry(QRect(660, 210, 201, 21))
        self.tableWidget_users = QTableWidget(self.centralwidget)
        self.tableWidget_users.setObjectName(u"tableWidget_users")
        self.tableWidget_users.setGeometry(QRect(10, 40, 431, 191))
        self.tableWidget_email = QTableWidget(self.centralwidget)
        self.tableWidget_email.setObjectName(u"tableWidget_email")
        self.tableWidget_email.setEnabled(False)
        self.tableWidget_email.setGeometry(QRect(450, 70, 411, 131))
        MainWindow.setCentralWidget(self.centralwidget)
        QWidget.setTabOrder(self.lineEdit_users, self.pushButton_search)
        QWidget.setTabOrder(self.pushButton_search, self.tableWidget_users)
        QWidget.setTabOrder(self.tableWidget_users, self.lineEdit_ip)
        QWidget.setTabOrder(self.lineEdit_ip, self.pushButton_ip)
        QWidget.setTabOrder(self.pushButton_ip, self.tableWidget_email)
        QWidget.setTabOrder(self.tableWidget_email, self.lineEdit_server)
        QWidget.setTabOrder(self.lineEdit_server, self.pushButton_edit)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Mail", None))
        self.lineEdit_ip.setText("")
        self.pushButton_ip.setText(QCoreApplication.translate("MainWindow", u"\u041e \u0441\u0438\u0441\u0442\u0435\u043c\u0435", None))
        self.label_fqdn.setText("")
        self.label_status.setText("")
        self.pushButton_search.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0438\u0441\u043a", None))
        self.lineEdit_server.setText("")
        self.pushButton_edit.setText(QCoreApplication.translate("MainWindow", u"\u0418\u0437\u043c\u0435\u043d\u0438\u0442\u044c", None))
    # retranslateUi

