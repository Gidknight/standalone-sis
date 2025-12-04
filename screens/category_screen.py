from PyQt5.QtWidgets import QWidget

from db.connect import create_connection, get_now

from screens.screen_builders import CRUScreenBuilder


class CategoryWindow(CRUScreenBuilder):
    def __init__(self, parent:QWidget = None, ):
        super().__init__(parent, title="Category")

        self.setFormItems([{"label":"Name", "type": "text"} ])

        self.submit_btn.clicked.connect(lambda: self.handle_creation("INSERT INTO category (name, createdAt) VALUES (?,?);", (self.inputs["name_input"].get_value(), get_now(),)))


        self.create_table("SELECT * FROM category;")
        
        self.update_btn.clicked.connect(lambda: self.handle_update("UPDATE category set name=? WHERE id =?;", [1,0]))