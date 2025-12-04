import sys, os, datetime
import sqlite3
from PyQt5.QtWidgets import   QApplication, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QTabWidget

from Modules.customers.customers_list import CustomerList
from screens.login_screen import LoginScreen
from screens.onboarding_screen import OnBoardingScreen
from db.connect import create_connection
APP_NAME ="Akyerit Accounting Solution"

           

def check_db():
    
    conn = create_connection()
    cursor = conn.cursor()
    users =cursor.execute("""SELECT * FROM user""").fetchall()
    conn.close()
    return users

def create_tables():
    
    conn = create_connection()
    print("Connected to db")
    cursor = conn.cursor()
    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS "user"(
            "id" Integer PRIMARY KEY AUTOINCREMENT,
            "full_name" Text NOT NULL,
            "user_name" Text NOT NULL,
            "password" Text NOT NULL,
            "email" Text NOT NULL,
            "contact" Text,
            "createdAt" Text NOT NULL,
            "role" Text NOT NULL DEFAULT user,
            "status" Boolean NOT NULL DEFAULT 1,
            CONSTRAINT "unique_email" UNIQUE ( "email" ),
            CONSTRAINT "unique_contact" UNIQUE ( "contact" ) );
            """)

        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS "category"(
            "id" Integer NOT NULL PRIMARY KEY AUTOINCREMENT,
            "name" Text NOT NULL,
            "createdAt" Text NOT NULL,
            CONSTRAINT "unique_name" UNIQUE ( "name" ) );
                    """)
        
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS "product"(
        "id" Integer PRIMARY KEY AUTOINCREMENT,
        "name" Text,
        "category_id" Integer,
        "pack_qty" Integer,
        "unit_qty" Integer,
        "qty_in_pack" Integer,
        "retail" Boolean DEFAULT 0,
        "createdAt" Text NOT NULL,
        CONSTRAINT "lnk_category_product" FOREIGN KEY ( "category_id" ) REFERENCES "category"( "id" )
    ); 
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS "stockin"(
            "id" Integer PRIMARY KEY,
            "product_id" Integer NOT NULL,
            "pack_qty" Integer NOT NULL,
            "unit_qty" Integer NOT NULL DEFAULT 0,
            "createdAt" Text NOT NULL,
            "pack_price" Double,
            "unit_price" Double,
            "unit" Text,
            "supplier_id" Integer Not NULL,
            CONSTRAINT "lnk_product_stockin" FOREIGN KEY ( "product_id" ) REFERENCES "product"( "id" )
            CONSTRAINT "lnk_supplier_stockin" FOREIGN KEY ( "supplier_id" ) REFERENCES "supplier"( "id" )
        );
                    """)
        
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS "customerInvoice"(
        "id" Integer NOT NULL PRIMARY KEY AUTOINCREMENT,
        "createdAt" Text NOT NULL,
        "user_id" Integer NOT NULL,
                    
        CONSTRAINT "lnk_user_customerInvoice" FOREIGN KEY ("user_id") REFERENCES "user"("id") );                   
        """)

        cursor.execute("""
    CREATE TABLE IF NOT EXISTS "customerInvoiceLine"(
        "id" Integer NOT NULL PRIMARY KEY AUTOINCREMENT,
        "invoiceId" Integer NOT NULL,
        "product_id" Integer NOT NULL,
        "unit" Text NOT NULL,
        "cost_price" Double NOT NULL,
        "selling_price" Double NOT NULL,
        "qty" Double NOT NULL,
        "profit" Double NOT NULL,
        CONSTRAINT "lnk_customerInvoice_customerInvoiceLine" FOREIGN KEY ( "invoiceId" ) REFERENCES "customerInvoice"( "id" ),
        CONSTRAINT "lnk_product_customerInvoiceLine" FOREIGN KEY ( "product_id" ) REFERENCES "product"( "id" )
    );                   
    """)

        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS "supplier"(
        "id" Integer NOT NULL PRIMARY KEY,
        "name" Text NOT NULL,
        "address" Text );   
                    """)
        
        conn.commit()
    
    except Exception as e:
        print(f"Error Creating Tables: {e}")
    
    conn.close()
    



if __name__ == "__main__":
    # check_expiration()

    # connect to db
    app = QApplication(sys.argv)
    create_tables()
    users = check_db()
    if(len(users) ==0):
        print("go to onboarding pasge")
        onboarding_screen = OnBoardingScreen()
        onboarding_screen.show()
    
    else:

        login_screen = LoginScreen(APP_NAME)
        # while(login_screen.isLogin == False):
        login_screen.show()
    
   
    
    sys.exit(app.exec_())
    # app.exec_()



# pyinstaller --onefile --windowed --icon=icon.ico main.py --add-data=icon.ico:.;