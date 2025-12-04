from PyQt5.QtWidgets import QLineEdit, QLabel, QHBoxLayout, QWidget,QVBoxLayout;

class TextInputWithLabel(QWidget):
    def __init__(self, label="hello world",type="text | password | number", parent=None):
        super().__init__(parent)
        layout = QHBoxLayout()
        self.input = QLineEdit()
        self.input.setStyleSheet("""
                                 QLineEdit {padding:2px 4px; border:1px solid #aaa; border-radius:3px;
                                 background-color:#f9f9f9; font-size:14px}
                                 QLineEdit:focus {
                                 border: 1px solid #0078ff; background-color:white}
                                 """)
        match type:
            
            case "password":
                self.input.setEchoMode(QLineEdit.Password)
            case "number":
                pass
            
        
        main_layout = QVBoxLayout()
        label_text = QLabel(label+":")
        label_text.setStyleSheet("font-size:14px; font-weight:semibold; text-transform:capitalize")
        self.error_text = QLabel("")
        self.error_text.setStyleSheet("font-size:10px; color:red; text-transform:capitalize")

        # layout.addWidget(label_text)
        layout.addWidget(self.input)
        main_layout.addLayout(layout)
        main_layout.addWidget(self.error_text)
        self.setLayout(main_layout)

    def get_value(self):
        return self.input.text()
    
    def set_value(self, value):
        self.input.setText(value)

    def set_error_text(self, value):
        self.error_text.setText(value)
        

    