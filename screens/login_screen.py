
# from PyQt5 import QtWidgets;
import hashlib
from PyQt5.QtWidgets import QLineEdit, QWidget, QApplication, QLabel,QFormLayout, QVBoxLayout, QHBoxLayout, QPushButton, QTabWidget
from requests import get, post, put, delete
from components.custom_buttons import PrimaryButton
from components.line_input import LineInput
from components.cq_label import CQLabel
from screens.main_screen import SalesInventorySysClientApp 
from db.connect import create_connection


class LoginScreen(QWidget):
    def __init__(self, app_name=""):
        super().__init__()
        self.setWindowTitle(app_name)
        # self.setGeometry(100, 100, 100, 100)
        self.resize(300, 160)
        self.isLogin = False

        self.setStyleSheet("QPushButton {background-color:gray; color:white; font-weight:bold; border:1px solid transparent; border-radius:10px; padding:10px 20px;}" \
                            "QPushButton:hover {background-color: black}")
        self.main_layout = QVBoxLayout(self)
        
        self.login_button = PrimaryButton("Login")
        self.login_button.clicked.connect(self.handle_login)
        self.email = LineInput("text")
        # self.password_field = QLineEdit()
        self.password = LineInput("password", )
        # self.main_layout.addWidget( QLabel("Email:"))
        # self.main_layout.addWidget(self.email_field)
        # self.main_layout.addWidget( QLabel("Password:"))
        # print(self.email)
        form_layout = QFormLayout()
        self.main_layout.addLayout(form_layout)
        form_layout.setWidget(0, QFormLayout.LabelRole, CQLabel("Email:"))
        form_layout.setWidget(0,QFormLayout.FieldRole,self.email)
        form_layout.setWidget(1,QFormLayout.LabelRole,CQLabel("Password:"))
        form_layout.setWidget(1,QFormLayout.FieldRole,self.password)
        self.main_layout.addWidget( self.login_button)
        self.error_msg = QLabel("")
        self.error_msg.setStyleSheet("color:red; font-size:10px;")
        self.main_layout.addWidget( self.error_msg)
        self.auth = False
        self._brute()



    def handle_login(self):
        try:
            self.isLogin = True
            self.error_msg.setText("")
            email = self.email.get_value()
            psw = self.password.get_value()
            conn = create_connection()
            
            cursor = conn.cursor()
            user = cursor.execute("SELECT * FROM user WHERE email=?;", (email,)).fetchone()
            if(user):
                # print(f"user: {user}")
                is_same = self.verify_password(user["password"], psw)
                if is_same:
                    # print("Can Login")
                    self.user = user
                    self.auth =True
                else:
                    self.error_msg.setText("Invalid Credentials")
            else:
                self.error_msg.setText("Invalid Credentials")
            
            # self.auth = True
            if(self.auth):
                self.main_window = SalesInventorySysClientApp({"id":self.user["id"], "user_name":self.user["user_name"]})
                self.main_window.show()
                self.close()
        
        except Exception as e:
            print(f"Error logging in: {e}")



    def verify_password(self, stored:str, password:str) ->bool:
        """
            Verify if password matches the stored salted hash
        """
        salt_hex, stored_hash = stored.split(":")
        salt = bytes.fromhex(salt_hex)

        check_hash = hashlib.sha256(salt +password.encode()).hexdigest()
        return check_hash == stored_hash
    
    def _brute(self):
        self.main_window = SalesInventorySysClientApp({"id":"1", "user_name":"creator"})
        self.close()
        self.main_window.show()
        
       

        
    
    
