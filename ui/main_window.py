from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QTableWidget, QTableWidgetItem, QLineEdit, 
                             QLabel, QHeaderView, QMessageBox)
from PyQt6.QtCore import Qt
import data_manager
from ui.student_dialog import StudentDialog

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Grade Manager")
        self.resize(600, 400)
        
        self.students = data_manager.load_data()
        
        # Central Widget and Layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        
        # Search Layout
        self.search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by name...")
        self.search_input.textChanged.connect(self.filter_students)
        self.search_layout.addWidget(QLabel("Search:"))
        self.search_layout.addWidget(self.search_input)
        self.main_layout.addLayout(self.search_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Name", "Subject", "Grade"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.main_layout.addWidget(self.table)
        
        # Buttons Layout
        self.btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("Add Student")
        self.edit_btn = QPushButton("Edit Selected")
        self.delete_btn = QPushButton("Delete Selected")
        
        self.add_btn.clicked.connect(self.add_student)
        self.edit_btn.clicked.connect(self.edit_student)
        self.delete_btn.clicked.connect(self.delete_student)
        
        self.btn_layout.addWidget(self.add_btn)
        self.btn_layout.addWidget(self.edit_btn)
        self.btn_layout.addWidget(self.delete_btn)
        self.main_layout.addLayout(self.btn_layout)
        
        # Average Label
        self.avg_label = QLabel("Class Average: N/A")
        self.main_layout.addWidget(self.avg_label)
        
        self.refresh_table()

    def refresh_table(self):
        self.table.setRowCount(0)
        search_text = self.search_input.text().lower()
        
        total_grade = 0
        count = 0
        
        for i, student in enumerate(self.students):
            if search_text and search_text not in student["name"].lower():
                continue
            
            row_position = self.table.rowCount()
            self.table.insertRow(row_position)
            
            # Use data role to store the original index for editing/deleting
            name_item = QTableWidgetItem(student["name"])
            name_item.setData(Qt.ItemDataRole.UserRole, i)
            
            self.table.setItem(row_position, 0, name_item)
            self.table.setItem(row_position, 1, QTableWidgetItem(student["subject"]))
            self.table.setItem(row_position, 2, QTableWidgetItem(str(student["grade"])))
            
            total_grade += student["grade"]
            count += 1
            
        if count > 0:
            avg = total_grade / count
            self.avg_label.setText(f"Class Average: {avg:.2f}")
        else:
            self.avg_label.setText("Class Average: N/A")

    def filter_students(self):
        self.refresh_table()

    def add_student(self):
        dialog = StudentDialog(self)
        if dialog.exec():
            new_data = dialog.get_data()
            self.students.append(new_data)
            data_manager.save_data(self.students)
            self.refresh_table()

    def edit_student(self):
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Selection Error", "Please select a student to edit.")
            return
        
        original_index = self.table.item(selected_row, 0).data(Qt.ItemDataRole.UserRole)
        student_data = self.students[original_index]
        
        dialog = StudentDialog(self, student_data)
        if dialog.exec():
            updated_data = dialog.get_data()
            self.students[original_index] = updated_data
            data_manager.save_data(self.students)
            self.refresh_table()

    def delete_student(self):
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Selection Error", "Please select a student to delete.")
            return
        
        confirm = QMessageBox.question(self, "Confirm Delete", 
                                     "Are you sure you want to delete this student record?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if confirm == QMessageBox.StandardButton.Yes:
            original_index = self.table.item(selected_row, 0).data(Qt.ItemDataRole.UserRole)
            self.students.pop(original_index)
            data_manager.save_data(self.students)
            self.refresh_table()
