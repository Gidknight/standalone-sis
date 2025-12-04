from PyQt5.QtWidgets import QLineEdit, QDoubleSpinBox, QLabel,QComboBox, QHBoxLayout, QWidget,QVBoxLayout;

class LineInput(QWidget):
    def __init__(self, type="text | password | number | combo", data={"combo_items":[], "max_num":200.0, "min_num":-200.0}, parent=None, ):
        super().__init__(parent)
        # layout = QHBoxLayout()
        self.type = type
        self.input = QLineEdit()
        self.input.setStyleSheet("""
                                 QLineEdit {padding:2px 4px; border:1px solid #aaa; border-radius:3px;
                                 background-color:#f9f9f9; font-size:14px}
                                 QLineEdit:focus {
                                 border: 1px solid #0078ff; background-color:white}
                                 """)
        match type:
            case "number":
                self.input = QDoubleSpinBox()
                self.input.setMaximum(data["max_num"])
                self.input.setMinimum(data["min_num"])
                
            case "password":
                self.input.setEchoMode(QLineEdit.Password)
                
            case "combo":
                self.input = QComboBox()
                self.input.addItems(data["combo_items"])
                
            
        
        main_layout = QVBoxLayout()
       
        # label_text.setStyleSheet("font-size:14px; font-weight:semibold; text-transform:capitalize")
        self.error_text = QLabel("")
        self.error_text.setStyleSheet("font-size:10px; color:red; text-transform:capitalize")

        # layout.addWidget(label_text)
        main_layout.addWidget(self.input)
        # main_layout.addLayout(layout)
        main_layout.addWidget(self.error_text)
        self.setLayout(main_layout)

    def get_value(self):
        value=""
        if self.type == "combo":
            value = self.input.currentText()
        elif self.type =="text":
            value=self.input.text()
        elif self.type =="number":
            value = float(self.input.text())
        return value
    
    def set_value(self, value):
        if self.type =="text":

            self.input.setText(value)
        elif self.type =="number":
            self.input.setValue(0.00)

    def set_error_text(self, value):
        self.error_text.setText(value)
        

    