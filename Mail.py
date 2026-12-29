import ipaddress
import re
import socket
import sys
import winreg
from subprocess import run

from ldap3 import Server, Connection
from ldap3.utils.conv import escape_filter_chars
from ping3 import ping
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QAbstractItemView, QApplication, QHeaderView, QMainWindow, QTableWidgetItem

from Ui.Ui_Mail import Ui_MainWindow

PATH = "\\SOFTWARE\\Microsoft\\Office\\16.0\\Outlook\\Profiles\\Outlook\\9375CFF0413111d3B88A00104B2A6676"

r = run(["powershell", "-NoProfile", "-Command", "(Get-ADDomainController -Discover -Service PrimaryDC).HostName"], capture_output=True, text=True, shell=True)
dc_name = r.stdout.strip()
parts = dc_name.split(".")[1:]
base_dn = ",".join(f"dc={p}" for p in parts)


class Mail(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.lineEdit_users.returnPressed.connect(self.search)
        self.ui.pushButton_search.clicked.connect(self.search)
        self.ui.tableWidget_users.setColumnCount(2)
        self.ui.tableWidget_users.setHorizontalHeaderLabels(["Имя", "Подразделение"])
        self.ui.tableWidget_users.horizontalHeader().setDefaultAlignment(Qt.AlignLeft)
        self.ui.tableWidget_users.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.ui.tableWidget_users.horizontalHeader().setStretchLastSection(True)
        self.ui.tableWidget_users.verticalHeader().setVisible(False)
        self.ui.tableWidget_users.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.ui.tableWidget_users.clicked.connect(self.selected)
        self.ui.pushButton_ip.clicked.connect(self.get_ret)
        self.ui.tableWidget_email.setColumnCount(2)
        self.ui.tableWidget_email.setHorizontalHeaderLabels(["Email", "POP3 и SMTP Server"])
        self.ui.tableWidget_email.horizontalHeader().setDefaultAlignment(Qt.AlignLeft)
        self.ui.tableWidget_email.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.ui.tableWidget_email.horizontalHeader().setStretchLastSection(True)
        self.ui.tableWidget_email.verticalHeader().setVisible(False)
        self.ui.tableWidget_email.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.ui.tableWidget_email.clicked.connect(self.selected_2)
        self.ui.pushButton_edit.clicked.connect(self.edit)

    def clear_enter(self):
        self.ui.tableWidget_users.setSortingEnabled(False)
        self.ui.tableWidget_users.setRowCount(0)
        self.ui.lineEdit_ip.clear()
        self.ui.lineEdit_ip.setEnabled(False)
        self.ui.pushButton_ip.setEnabled(False)
        self.ui.label_fqdn.clear()
        self.ui.label_status.clear()
        self.clear_selected()

    def clear_selected(self):
        self.ui.tableWidget_email.setRowCount(0)
        self.ui.tableWidget_email.setEnabled(False)
        self.ui.lineEdit_server.clear()
        self.ui.lineEdit_server.setEnabled(False)
        self.ui.pushButton_edit.setEnabled(False)

    def search(self):
        self.clear_enter()
        query = escape_filter_chars(self.ui.lineEdit_users.text())
        if not query:
            return
        
        s = Server(dc_name, use_ssl=True)
        c = Connection(s, authentication="SASL", sasl_mechanism="GSSAPI", auto_bind=True)
        filters = "(objectCategory=person)(!(userAccountControl:1.2.840.113556.1.4.803:=2))"
        attr = ["cn", "canonicalName", "info", "objectSid"]
        search_filter = f"(&{filters}(|(cn=*{query}*)(info=*{query}*)(company=*{query}*)(department=*{query}*)(sAMAccountName=*{query}*)))"
        c.search(base_dn, search_filter, attributes=attr)
        for entry in c.entries:
            row = self.ui.tableWidget_users.rowCount()
            self.ui.tableWidget_users.insertRow(row)
            item = QTableWidgetItem(entry.cn.value)
            info = entry.info.value if entry.info else ""
            m = re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", str(info)) if info else None
            ip = m.group(0) if m else ""
            item.setData(Qt.UserRole, ip)
            item.setData(Qt.UserRole + 1, entry.objectSid.value)
            dept = entry.canonicalName.value.split("/")[1]
            item.setData(Qt.UserRole + 2, dept)
            self.ui.tableWidget_users.setItem(row, 0, item)
            self.ui.tableWidget_users.setItem(row, 1, QTableWidgetItem(item.data(Qt.UserRole + 2)))
        self.ui.tableWidget_users.setSortingEnabled(True)

    def selected(self):
        self.ui.lineEdit_ip.setEnabled(True)
        self.ui.pushButton_ip.setEnabled(True)
        item = self.ui.tableWidget_users.item(self.ui.tableWidget_users.currentRow(), 0)
        ip = item.data(Qt.UserRole) if item else ""
        if not ip:
            self.ui.lineEdit_ip.clear()
            self.ui.label_fqdn.clear()
            self.ui.label_status.clear()
            self.clear_selected()
            return
        self.ui.lineEdit_ip.setText(ip)
        self.get_ret()

    def get_ret(self):
        self.clear_selected()
        ip = self.ui.lineEdit_ip.text().strip()
        if not ip:
            return
        try:
            ipaddress.ip_address(ip)
        except ValueError:
            self.ui.label_status.setText("Некорректный IP")
            self.ui.label_status.setStyleSheet("color: red")
            self.clear_selected()
            return
        try:
            fqdn = socket.getfqdn(ip)
        except OSError:
            fqdn = ip
        if fqdn == ip or not fqdn:
            self.ui.label_fqdn.setText(ip)
            self.ui.label_status.clear()
            self.clear_selected()
            return
        self.ui.label_fqdn.setText(fqdn)
        try:
            alive = ping(ip, timeout=1)
        except OSError:
            alive = False
        if alive:
            self.ui.label_status.setText("В сети")
            self.ui.label_status.setStyleSheet("color: green")
            self.servers()
        else:
            self.ui.label_status.setText("Не в сети")
            self.ui.label_status.setStyleSheet("color: red")
            self.clear_selected()

    def servers(self):
        connect = winreg.ConnectRegistry(self.ui.lineEdit_ip.text(), winreg.HKEY_USERS)
        try:
            item = self.ui.tableWidget_users.item(self.ui.tableWidget_users.currentRow(), 0)
            sid = item.data(Qt.UserRole + 1)
            sub = f"{sid}{PATH}"
            open_key = winreg.OpenKey(connect, sub)
        except FileNotFoundError:
            return
        info_key = winreg.QueryInfoKey(open_key)[0]
        for i in range(info_key):
            try:
                enum = winreg.EnumKey(open_key, i)
                sub_enum = sub + "\\" + enum
                open_key_enum = winreg.OpenKey(connect, sub_enum)
                item = QTableWidgetItem(winreg.QueryValueEx(open_key_enum, "Email")[0])
                item.setData(Qt.UserRole, winreg.QueryValueEx(open_key_enum, "POP3 Server")[0])
                item.setData(Qt.UserRole + 1, sub_enum)
                row = self.ui.tableWidget_email.rowCount()
                self.ui.tableWidget_email.insertRow(row)
                self.ui.tableWidget_email.setItem(row, 0, item)
                self.ui.tableWidget_email.setItem(row, 1, QTableWidgetItem(item.data(Qt.UserRole)))
                self.ui.tableWidget_email.setEnabled(True)
            except OSError:
                pass

    def selected_2(self):
        item = self.ui.tableWidget_email.item(self.ui.tableWidget_email.currentRow(), 0)
        self.ui.lineEdit_server.setText(item.data(Qt.UserRole))
        self.ui.lineEdit_server.setEnabled(True)
        self.ui.pushButton_edit.setEnabled(True)

    def edit(self):
        ip = self.ui.lineEdit_server.text().strip()
        try:
            ipaddress.ip_address(ip)
        except ValueError:
            return
        connect = winreg.ConnectRegistry(self.ui.lineEdit_ip.text(), winreg.HKEY_USERS)
        item = self.ui.tableWidget_email.item(self.ui.tableWidget_email.currentRow(), 0)
        open_key = winreg.OpenKey(connect, item.data(Qt.UserRole + 1), access=winreg.KEY_SET_VALUE)
        winreg.SetValueEx(open_key, "POP3 Server", None, winreg.REG_SZ, self.ui.lineEdit_server.text())
        winreg.SetValueEx(open_key, "SMTP Server", None, winreg.REG_SZ, self.ui.lineEdit_server.text())
        self.clear_selected()
        self.servers()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Mail()
    window.show()
    app.exec()
