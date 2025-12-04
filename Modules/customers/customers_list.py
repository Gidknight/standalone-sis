from PyQt5.QtWidgets import QDialog, QWidget, QApplication, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QTabWidget

class CustomerList(QDialog):
    def __init__(self, parent= ..., flags={"name":"ayo"}):
        super().__init__(
            # parent, 
            # flags
            )
        self.setWindowTitle("Customer List")
        self.setGeometry(100, 100, 800, 500)
        
        layout = QHBoxLayout()
        layout.addWidget(QLabel("Customer List: "+ flags["name"]))
        self.setLayout(layout)