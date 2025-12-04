
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap, QIcon, QImage
from PyQt5.QtWidgets import QStackedWidget,QMainWindow, QDialog, QStackedLayout, QGridLayout,QWidget, QApplication, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QTabWidget
from requests import get, post, put, delete
from components.loading_dialog import LoadingDialog
from components.custom_buttons import PrimaryButton
from Modules.customers.customers_list import CustomerList
from screens.category_screen import CategoryWindow

APP_NAME ="Akyerit Accounting Solution"

class SalesInventorySysClientApp(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle(APP_NAME)
        self.setGeometry(100, 100, 1000, 500)
        self.setWindowIcon(QIcon("icon.ico"))
        self.loading_dialog = LoadingDialog()
        self.loading = False
        self.tabs = ["Business Status", "Customers & Sales","Vendors & purchases", "Reports", "Profile"]
        self.active_tab = self.tabs[0]
        self.nav_buttons = []
        self.init_ui()

    

    def set_loading(self, state=False, message="Loading..."):
        if state:
            self.loading_dialog.label.setText(message)
            self.loading_dialog.show()
            QApplication.processEvents()  # Ensures the dialog appears immediately
        else:
            self.loading_dialog.hide()

    def _init_ui(self):
        self.set_loading(True)

        self.main_layout = QHBoxLayout()
        nav_layout = QVBoxLayout()
        self.container = QGridLayout
        # self.top_layout = QHBoxLayout()
        # self.tab_layout = QTabWidget()
        # self.tab_1 = QWidget()
        # self.tab_2 = QWidget()
        

        # for tab_name in self.tabs:
        #     btn = QPushButton(tab_name)
        #     btn.setObjectName(tab_name)
        #     # btn.setObjectName(tab_name)
        #     if self.active_tab == tab_name:
        #         btn.setStyleSheet("background-color:blue")
        #     btn.clicked.connect(lambda: self.switch_tab(tab_name))
        #     self.top_layout.addChildWidget(btn)
        #     self.nav_buttons.append(btn)
        #     self.top_layout.addWidget(btn)
        #     print(f"{tab_name} is added")
        
        # self.main_layout.addLayout(self.top_layout)

        self.main_layout.addLayout(nav_layout, 2)
        self.main_layout.addLayout(self.container, 5)
        self.set_loading(False)

    def view_customers(self):
        self.customer_list_window = CustomerList()
        self.customer_list_window.show()
        pass

    def init_ui(self):
        self.set_loading(True)
        self.main_layout = QHBoxLayout(self)
        self.sidebar_layout = QVBoxLayout()
        side_widget = QWidget()
        # side_widget.setStyleSheet("background-color:brown")
        dashboard_btn = QPushButton("Dashboard")
        dashboard_btn.clicked.connect(lambda: self.stack_widget.setCurrentIndex(0))
        report_btn = QPushButton("Report")
        report_btn.clicked.connect(lambda: self.stack_widget.setCurrentIndex(1))

        self.sidebar_layout.addWidget(dashboard_btn)
        self.sidebar_layout.addWidget(report_btn)

        self.stack_widget = QStackedWidget()
        self.stack_widget.setCurrentIndex(0)
        self.dashboard = Dashboard(self.stack_widget)
        self.report = Report(self.stack_widget)


        
        self.stack_widget.addWidget(self.dashboard)
        self.stack_widget.addWidget(self.report)


        # self.stack_widget.addWidget(stack_make_sale)
        # self.body_layout = QGridLayout()
        # self.stack_layout.addWidget()

        # self.final_layout = QVBoxLayout()
        # self.sidebar_layout.setStyleSheet("QPushButton {background-color:gray; color:white; font-weight:bold; border:1px solid transparent; border-radius:10px; padding:10px 20px;}" \
        # "QPushButton:hover {background-color: black}")
        
        self.sidebar_layout.addWidget(side_widget)

           # Buttons
        # self.button_layout = QHBoxLayout()
        # self.load_button = QPushButton("Load Folder")
        # self.load_button = PrimaryButton("View Customer")
        # self.load_button.clicked.connect(self.view_customers)

       
        # self.submit_button.clicked.connect(self.submit_favorites)
        # self.button_layout.addWidget(self.load_button)
        
      
       
        # Preview 
        # self.preview_label = QLabel("Select a folder to start", self)
        # self.preview_label = ZoomLabel(self)

        # self.preview_label.setAlignment(Qt.AlignCenter)
        # self.preview_label.setMinimumHeight(500)
        # # self.preview_label.setMaximumHeight(500)
        # self.preview_label.setStyleSheet("background-color: #222; color:white;")
       
        # self.image_layout = QHBoxLayout()
        # self.image_layout.addWidget(self.prev_button, 5)
        # self.image_layout.addWidget(self.preview_label, 90)
        # self.image_layout.addWidget(self.next_button, 5)
        # # self.main_layout.addWidget(self.preview_label)
        # self.preview_layout.addLayout(self.image_layout, 70)
        
        # self.next_button.clicked.connect(self.view_next)
        # self.prev_button.clicked.connect(self.view_prev)

        # self.prev_button.hide()
        # self.next_button.hide()
        # # Controls
        # self.controls_layout = QVBoxLayout()
        # self.control_label = QLabel("Controls")
        # self.control_label.setStyleSheet("font-weight:bold;")
        # self.rotate_left_button = CustomButton("⟲ Rotate Left")
        # self.rotate_right_button = CustomButton("⟳ Rotate Right")
        
        # if self.current_preview_path == None:
        #     self.rotate_left_button.setDisabled(True)
        #     self.rotate_right_button.setDisabled(True)
        # else:
        #     self.rotate_left_button.setDisabled(False)
        #     self.rotate_right_button.setDisabled(False)


        # self.rotate_left_button.clicked.connect(lambda: self.rotate_preview(-90))
        # self.rotate_right_button.clicked.connect(lambda: self.rotate_preview(90))
        # # self.controls_layout.addWidget(self.control_label)
        # self.controls_layout.addWidget(self.rotate_left_button)
        # self.controls_layout.addWidget(self.rotate_right_button)
        # self.preview_layout.addLayout(self.controls_layout, 5)
        
        # # Thumnails
        # self.scroll_area = QScrollArea()
        # self.scroll_area.setWidgetResizable(True)
        # self.thumb_container =QFrame()
        
        # self.thumb_layout =QHBoxLayout(self.thumb_container)
        # self.total_images_label = QLabel("No Picture, Select Folder Upload Pictures")
        # self.scroll_area.setWidget(self.thumb_container)
        # self.scroll_area.setMaximumHeight(160)

        # # Favorites
        # self.fav_label = QLabel(f"Selected: {self.fav_count}")
        # self.fav_label.setStyleSheet(
        #     "font-weight:bold;"
        # )
        # self.fav_area = QScrollArea()
        # self.fav_area.setWidgetResizable(True)
        # self.fav_container =QFrame()
        # self.fav_layout =QVBoxLayout(self.fav_container)
        # self.fav_area.setWidget(self.fav_container)
        # self.fav_area.setFixedWidth(200)
        
        self.main_layout.addLayout(self.sidebar_layout, 2)
        self.main_layout.addWidget(self.stack_widget, 6)
        # self.sidebar_layout
        # self.top_layout.addLayout(self.preview_layout, 70)
        # self.top_layout.addLayout(self.final_layout, 25)
        # self.button_layout.addWidget(self.load_button, 25)
        # self.final_layout.addWidget(self.fav_label)
        # self.final_layout.addWidget(self.fav_area)
        # self.final_layout.addWidget(self.submit_button)
        # self.main_layout.addLayout(self.top_layout, 70)
        # self.main_layout.addWidget(self.total_images_label)
        # self.main_layout.addWidget(self.scroll_area, 30)

        self.set_loading(False)

    def switch_tab(self, tab_name):
        self.set_loading(True)
        print(tab_name)
        if tab_name:
           
            for btn in self.nav_buttons:
                # print(btn)
                if btn.objectName != tab_name:
                    btn.setStyleSheet("background-color: transparent")
                    print("no")
                else:
                    btn.setStyleSheet("background-color: blue")
                    print("blue")
            if self.active_tab != tab_name:
                self.active_tab = tab_name

        self.set_loading(False)
 

class DashBtn(QWidget):
    def __init__(self, label="label"):
        super().__init__()
        self.btn = QPushButton(label)
        # self.btn.clicked.connect(self.main_action)
        my_layout = QHBoxLayout()

        my_layout.addWidget(self.btn)
        self.setLayout(my_layout)
        

    def main_action(self):

        pass

class StackMaker(QWidget):
    def __init__(self,  parent:QStackedWidget, title="Title"):
        super().__init__(parent, )
        self.main_layout = QVBoxLayout()
        self.header_layout = QHBoxLayout()
        title_label = QLabel(title)
        title_label.setStyleSheet("font-size:30px; font-weight:bold; color:gray;")
        self.header_layout.addWidget(title_label)
        self.body_layout = QGridLayout()
        self.main_layout.addLayout(self.header_layout)
        self.main_layout.addLayout(self.body_layout)




        self.setLayout(self.main_layout)


class Dashboard(StackMaker):
    def __init__(self, parent:QStackedWidget = None):
        super().__init__( parent, title="Dashboard")

        category_btn = DashBtn(label="Product Categories")
        category_btn.btn.clicked.connect(self.open_categories)

        self.body_layout.addWidget(category_btn)

    def open_categories (self):
        window = CategoryWindow()
        
        # window.setWindowTitle("Products")
        window.show()
         

class Report(StackMaker):
    def __init__(self, parent:QStackedWidget):
        super().__init__(parent, title="Report")
       


