from PyQt5.QtWidgets import QWidget

from db.connect import create_connection, get_now

from screens.screen_builders import CRUScreenBuilder


class SupplierWindow(CRUScreenBuilder):
    def __init__(self, parent:QWidget = None, ):
        super().__init__(parent, title="Supplier")

        self.setFormItems([{"label":"Name", "type": "text"}, {"label":"Address","type":"text"} ])

        self.submit_btn.clicked.connect(lambda: self.handle_creation("INSERT INTO supplier (name, address) VALUES (?,?);", (self.inputs["name_input"].get_value(), self.inputs["address_input"].get_value())))


        self.create_table("SELECT * FROM supplier;")
        
        self.update_btn.clicked.connect(lambda: self.handle_update("UPDATE supplier set name=?,address=? WHERE id =?;", [1,2,0]))