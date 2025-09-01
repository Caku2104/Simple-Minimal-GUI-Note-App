import sys
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QLabel, QTextEdit, QHBoxLayout # type: ignore

class NoteApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(520, 300, 800, 600)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Notes App")

        main_layout = QVBoxLayout(self)

        self.label = QLabel("--- Your Note ---")
        main_layout.addWidget(self.label)

        self.text_edit = QTextEdit()
        main_layout.addWidget(self.text_edit, stretch=1)

        button_layout = QHBoxLayout()
        self.save_button = QPushButton("Save")
        self.clear_button = QPushButton("Clear")
        button_layout.addWidget(self.save_button)
        button_layout.addWidget(self.clear_button)
        main_layout.addLayout(button_layout)

        self.setLayout(main_layout)

        self.setMouseTracking(True)

        self.save_button.setObjectName("save_button")
        self.clear_button.setObjectName("clear_button")


        self.setStyleSheet("""
            QPushButton{
                        font-size: 20px;
                        font-family: Times New Roman;
                        padding: 15px;
                        font-weight: bold;
                        background-color: hsl(149, 100%, 65%);
                        margin: 20px;
                        border: 2px solid;
                        border-radius: 10px;
                        color: rgb(0, 10, 18);
                            }
            QPushButton#save_button:hover{
                        background-color: hsl(149, 100%, 80%);
                           }
            QPushButton#clear_button:hover{
                        background-color: hsl(149, 100%, 80%);
                           }
            QLabel{
                        font-size: 50px;
                        font-family: Times New Roman;
                           }
            QTextEdit{
                        font-size: 15px;
                           }
                        """)
        
        self.save_button.clicked.connect(self.save_note)
        self.clear_button.clicked.connect(self.clear_note)
        
    
    def save_note(self):
        with open("notes.txt", "w", encoding="utf-8") as f:
            f.write(self.text_edit.toPlainText())

    def clear_note(self):
        self.text_edit.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    note_app = NoteApp()
    note_app.show()
    sys.exit(app.exec())