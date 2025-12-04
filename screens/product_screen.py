from PyQt5.QtWidgets import QWidget

from db.connect import create_connection, get_now

from screens.screen_builders import CRUScreenBuilder


class ProductWindow(CRUScreenBuilder):
    def __init__(self, parent:QWidget = None, ):
        super().__init__(parent, title="Product")
        categories = self.get_categories()
        category_names = [str(obj["name"]) for obj in categories]
        self.setFormItems([ {"label":"Name", "type": "text",}, 
                            {"label":"Pack Qty","type":"number"},
                            {"label":"Category","type":"combo", 
                             "data":{
                                 "combo_items":category_names
                                 }
                            },
                            {"label":"As Retail","type":"combo", "data":{"combo_items":["True", "False"]}},
                            {"label":"Qty in pack","type":"number"}, 
                            {"label":"Unit Qty","type":"number"}, 
                        ])
        
        self.submit_btn.clicked.connect(lambda: self.handle_creation("INSERT INTO product (name, category_id, pack_qty, qty_in_pack, unit_qty, retail, createdAt) VALUES (?,?,?,?,?,?,?);", 
                                                                     (self.inputs["name_input"].get_value(), 
                                                                      int(self._find(categories,"name", self.inputs["category_input"].get_value())["id"]),
                                                                      float(self.inputs["pack_qty_input"].get_value()),
                                                                      float(self.inputs["qty_in_pack_input"].get_value()),
                                                                      float(self.inputs["unit_qty_input"].get_value()),
                                                                      self._check_bool(self.inputs["as_retail_input"].get_value()),
                                                                      get_now(),
                                                                      )))


        self.create_table("SELECT * FROM product;")
        
        self.update_btn.clicked.connect(lambda: self.handle_update("UPDATE product set name=?,address=? WHERE id =?;", [1,2,0]))


    def get_categories(self):

        conn = create_connection()
        try:
           
            cursor = conn.cursor()
            categories = cursor.execute("SELECT id, name FROM category;")
            categories = categories.fetchall()
            categories = self.convert_data(categories)
            # print(categories)
            conn.close()
            return categories
        except Exception as e:
            self.success_msg.setText("Error: ", e)
        
        conn.close()