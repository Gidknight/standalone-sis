import os
import sqlite3

class DatabaseManager:
    def __init__(self, db_name="akyerit_acct.db"):
        self.db_path = os.path.join(os.getcwd(), db_name)

        self.conn = sqlite3.connect(self.db_path)
        self.create_tables()


    # create tables
    def create_table(self):
        """
        it creates the tables if it doesnt exist
        """

        cursor = self.conn.cursor()
        cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS user (id INTEGER PRIMARY KEY AUTOINCREMENT,
                                        lastName TEXT NOT NULL,
                                        firstName TEXT NOT NULL,
                                        otherName TEXT NULL,
                                        userName TEXT NOT NULL,
                                        password TEXT NOT NULL,

                                        )
        """)
        cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS store (id INTEGER PRIMARY KEY AUTOINCREMENT,
                                        name TEXT NOT NULL,
                                        address TEXT NOT NULL,
                                        contact1 TEXT NOT NULL,
                                        email TEXT NOT NULL,
                                        website TEXT NULL,
                                        contact2 TEXT NULL

                                        )
        """)

        self.conn.commit()

    
    # Operations
    def add_user(self, data={lastName:"",firstName:"", otherName:"", password:"", userName:""}):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO user (lastName, firstName, otherName, userName, password) VALUES (?,?)
        """, (data.lastName, data.firstName, data.otherName,data.userName, data.password))
        self.conn.commit()
        pass
