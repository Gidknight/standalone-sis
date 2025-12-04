from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QPushButton


class PrimaryButton(QPushButton):
    def __init__(self, label):
        super().__init__(label)
        self.loading =False
        self.label = label
        self.setCursor(Qt.PointingHandCursor)
        self.setStyleSheet("""
            QPushButton {background-color:gray; color:white; font-weight:bold; border:1px solid transparent; border-radius:10px; padding:10px 20px;} \
            QPushButton:hover {background-color: purple} \
            
                           """)
        

    def is_loading(self, loading):

        if loading:
            self.setDisabled(True)
        else:
            self.setDisabled(False) 
    
    