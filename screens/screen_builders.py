from PyQt5.QtWidgets import QFormLayout,QTableWidget,QTableWidgetItem, QHeaderView,QLabel,QWidget, QHBoxLayout,QMainWindow,QVBoxLayout, QPushButton, QDialog
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtCore import Qt
from db.connect import create_connection, get_now
from components.cq_label import CQLabel
from components.line_input import LineInput
from components.custom_buttons import PrimaryButton


class CRUScreenBuilder(QWidget):
    def __init__(self, parent=None, title=""):
        super().__init__(parent)
        self.setWindowTitle(title +" Window")
        self.resize(600,600)
        self.setWindowIcon(QIcon("icon.ico"))
        # self.setStyleSheet("{background-color:gray; color:white; font-weight:bold; border:1px solid transparent; border-radius:10px; padding:10px 20px;}" \
        #                     " {background-color: black}")

        # CREATE
        main_layout = QVBoxLayout(self)
        self.top_layout = QHBoxLayout()
        self.top_layout.setObjectName("top_layer")
        self.body = QVBoxLayout()
        new_header = QLabel("Add New "+title)
        self.update_btn =None
        # self.setLayout(main_layout)
        # new_header.setStyleSheet("font-size:16; font-weight:bold;")


        self.creation_form_layout = QFormLayout()
        self.name_input = LineInput("text")
        self.success_msg = QLabel("")
        # self.success_msg.setStyleSheet("color:green;")
        self.submit_btn = PrimaryButton("Create")
        # submit_btn.clicked.connect(self.handle_creation)

        self.creation_form_layout.setWidget(0, QFormLayout.FieldRole, new_header)
       
        # self.create_table()
        # ASSIGN
        # top_layout.addWidget(new_header)
        self.top_layout.addLayout(self.creation_form_layout)
        self.top_layout.addWidget(self.submit_btn)

        main_layout.addLayout(self.top_layout)
        main_layout.addLayout(self.body)

    def setFormItems(self, arry:list):
        self.inputs ={}
        if len(arry):
            idx = 1
            for obj in arry:
             
                str_array = str(obj["label"]).split(" ")
                str_joined =""
                for i in str_array:
                    str_joined = str_joined + i+"_"
                label = str_joined.lower() +"input"
                # print(label)
                if "data" in obj:
                    input_field = LineInput(obj["type"], obj["data"])
                else:
                    input_field = LineInput(obj["type"] )

                self.inputs[label] = input_field
                # self[obj["label"]+"_input"] = LineInput(obj["type"])
                self.creation_form_layout.setWidget(idx, QFormLayout.LabelRole, CQLabel(obj["label"]+":"))
                self.creation_form_layout.setWidget(idx, QFormLayout.FieldRole, self.inputs[label])
                idx +=1
                
            self.creation_form_layout.setWidget(idx, QFormLayout.FieldRole, self.success_msg)

    def handle_creation(self, query="", params=()):
        try:
            # self.name_input.set_error_text("")
            self.success_msg.setText("")
            conn = create_connection()

            cursor = conn.cursor()

            
            cursor.execute(query, params)
            
            # count =cursor.fetchall()
            # print(f"cursor: {cursor}, count: {count}")
            conn.commit()
            self.success_msg.setText("Created Successfully")
            self.fill_table()
            for inp in self.inputs.values():
                inp.set_value("")
        except Exception as e:
            self.success_msg.setText(f"Error: {e}")

        conn.close()

    def create_table(self, query=""):
        # self.table_widget = QTableWidget()
        # tables = self.handle_get_all("SELECT id, name FROM category;")
        self.get_all_query = query
        # tables = self.handle_get_all()
        self.fill_table()

        if self.update_btn is None:
            self.update_btn = PrimaryButton("Update")
            # self.update_btn.clicked.connect(self.handle_update)
            self.body.addWidget(self.update_btn)
        

    def fill_table(self):
        columns =[]
        rows = []
        self._handle_get_all()
        # self.body.removeWidget(self.table_widget)
        if len(self.tables):
            self.table_widget = QTableWidget()
            columns = self._extract_columns(self.tables[0])
            self.table_widget.setRowCount(len(self.tables))
            rows = self._extract_rows(self.tables)
            
            # print(columns)
            self.table_widget.setColumnCount(len(columns))
            self.table_widget.setHorizontalHeaderLabels(columns)
            # c_idx =0
            # for col in columns:
            #     # print(col)
            #     self.table_widget.setItem(0,c_idx, QTableWidgetItem(col))
            #     c_idx += 1

            # self.table_widget.setItem(0,c_idx, QTableWidgetItem("Action"))
            r_idx = 0
            for row in rows:
                idx =0
                for i in row:
                    self.table_widget.setItem(r_idx, idx, QTableWidgetItem(i))
                    idx +=1

                # self.table_widget.setItem(r_idx, idx, QTableWidgetItem("Button goes here"))
                
                r_idx +=1


            # self.table_widget.setItem(1,0, QTableWidgetItem("first item"))
            # print(idx)
            # row count
            # colum count
            # self.table_widget.setColumnHidden(2, True)

            # set row names
            # self.table_widget.setEnabled(False)
            self.table_widget.horizontalHeader().setStretchLastSection(True)
            self.table_widget.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

            
            self.body.addWidget(self.table_widget)

            

            # self.lock_row(0)
        # pass

    def convert_data(self,data):
        result =[]
        if len(data): 
            result = [dict(obj) for obj in data]
        
        return result

    def _handle_get_all(self, ):
        # categories =[]
        # self.get_all_query = query
        conn = create_connection()
        cursor = conn.cursor()

        data = cursor.execute(self.get_all_query)
        data = data.fetchall()
        result=self.convert_data(data)

        
        

        conn.close()

        self.tables = result
        # return result
        
    
    def _extract_columns(self,obj):
        return [str(i) for i in obj]
    
    def _extract_rows(self, array):
        rows =[]

        for obj in array:
            _ =[str(value) for value in dict(obj).values()]

            rows.append(_)


        return rows


    def handle_update(self, query="", params=[]):
        self.success_msg.setText("")
        try:
            new_data = self._get_all_items_data()
            # print(new_data)

            conn = create_connection()
            cursor = conn.cursor()

            for row in new_data:
                # cursor.execute("UPDATE category set name=? WHERE id =?",(row[1],row[0],))
                # cursor.execute(query,(row[params[0]], row[params[1]]))
                # print(row[params[0]])
                tp = [str(row[i]) for i in params]
                # print(tp)
                new_tp = (*tp,)
                cursor.execute(query,new_tp)

            conn.commit()

            self.table_widget.update()
            self.success_msg.setText("Successfully Updated")
            # print("Success")

        except Exception as e:
            print("Error: ", e)
        conn.close()

       

    def _get_all_items_data(self):
        all_data =[]

        for row in range(self.table_widget.rowCount()):
            row_data=[]
            for col in range(self.table_widget.columnCount()):
                item = self.table_widget.item(row, col)
                if item is not None:
                    row_data.append(item.text())
                else:
                    print("not found")
            all_data.append(row_data)
        
        return all_data
    
    def _lock_row(self, row_index):
        """
        Lock a colum to read only
        """
        for col in range(self.table_widget.columnCount()):
            item = self.table_widget.item(row_index, col)
            if item is not None:
                item.setFlags(item.flags() & ~Qt.ItemIsEditable | Qt.ItemIsEnabled)

    def _find(self, iterable, identifier, value):
        """
        find and returns the dict
        """

        if len(iterable):
            for obj in iterable:
                if identifier in obj:
                    if value == obj[identifier]:
                        return obj
                else:
                    return None
                
        else:
            return None

    def _check_bool(self, value):
        if value =="True":
            return True
        else:
            return False

