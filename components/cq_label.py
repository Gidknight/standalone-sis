
from PyQt5.QtWidgets import QLabel, QWidget;

class CQLabel(QLabel):
    def __init__(self, text="",parent = None):
        super().__init__(parent, )
        self.setText(text)

        self.setStyleSheet("font-size:14px; font-weight:semibold; text-transform:capitalize")