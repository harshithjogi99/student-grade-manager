from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QFormLayout, 
                             QLineEdit, QSpinBox, QDialogButtonBox, QMessageBox)

class StudentDialog(QDialog):
    def __init__(self, parent=None, student_data=None):
        super().__init__(parent)
        self.setWindowTitle("Add Student" if student_data is None else "Edit Student")
        self.setMinimumWidth(300)
        
        self.layout = QVBoxLayout(self)
        self.form_layout = QFormLayout()
        
        self.name_input = QLineEdit()
        self.subject_input = QLineEdit()
        self.grade_input = QSpinBox()
        self.grade_input.setRange(0, 100)
        
        if student_data:
            self.name_input.setText(student_data.get("name", ""))
            self.subject_input.setText(student_data.get("subject", ""))
            self.grade_input.setValue(student_data.get("grade", 0))
            
        self.form_layout.addRow("Name:", self.name_input)
        self.form_layout.addRow("Subject:", self.subject_input)
        self.form_layout.addRow("Grade:", self.grade_input)
        
        self.layout.addLayout(self.form_layout)
        
        self.buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        self.buttons.accepted.connect(self.validate_and_accept)
        self.buttons.rejected.connect(self.reject)
        self.layout.addWidget(self.buttons)

    def validate_and_accept(self):
        if not self.name_input.text().strip():
            QMessageBox.warning(self, "Validation Error", "Name cannot be empty.")
            return
        if not self.subject_input.text().strip():
            QMessageBox.warning(self, "Validation Error", "Subject cannot be empty.")
            return
        self.accept()

    def get_data(self):
        return {
            "name": self.name_input.text().strip(),
            "subject": self.subject_input.text().strip(),
            "grade": self.grade_input.value()
        }
