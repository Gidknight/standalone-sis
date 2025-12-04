import sys, os, datetime
import sqlite3
from PyQt5.QtWidgets import QApplication

from screens.category_screen import CategoryWindow
from screens.supplier_screen import SupplierWindow
from screens.product_screen import ProductWindow



if __name__ == "__main__":
    # check_expiration()

    # connect to db
    app = QApplication(sys.argv)
    

    window = ProductWindow()
    # while(login_screen.isLogin == False):
    window.show()
    
   
    
    sys.exit(app.exec_())
    # app.exec_()