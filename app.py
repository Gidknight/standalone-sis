import sys
from PyQt5.QtCore import Qt
from PyQt5 import QtWidgets
from PyQt5.uic import loadUi 
from PyQt5.QtGui import QPixmap, QIcon, QImage
from PyQt5.QtWidgets import  QDialog, QWidget, QApplication, QLabel, QVBoxLayout, QHBoxLayout, QPushButton
from requests import get, post, put, delete


class MainWindow(QDialog):
    def __init__(self):
        super(MainWindow).__init__()
        loadUi("./UIs/MainWindow.ui", self)


app = QApplication(sys.argv)


try:
    sys.exit(app.exec_())
except:
    print("Exiting")