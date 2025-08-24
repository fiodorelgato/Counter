import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
    QLabel
)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My App")
        self.setFixedSize(400, 300)
        root = QWidget()
        self.setCentralWidget(root)
        layout = QVBoxLayout(root)
        button_more = QPushButton("Add one")
        button_more.setFixedSize(120, 40)
        button_more.setStyleSheet(
            """
            QPushButton {
            border: 2px solid #2e2f30;
            border-radius: 8px;
            padding: 6px 12px;
            }

            QPushButton:hover {
            background-color: #2247a3;
            }
            """
        )
        button_less = QPushButton("Subtract one")
        button_less.setFixedSize(120, 40)
        button_less.setStyleSheet(
            """
            QPushButton {
            border: 2px solid #2e2f30;
            border-radius: 8px;
            padding: 6px 12;
            }

            QPushButton:hover {
            background-color: #2247a3;
            }
"""
        )
        self.text = QLabel("0")
        font = self.text.font()
        font.setPointSize(30)
        self.text.setFont(font)
        layout.addWidget(self.text, alignment=Qt.AlignCenter)
        layout.addWidget(button_more, alignment=Qt.AlignCenter)
        layout.addWidget(button_less, alignment=Qt.AlignCenter)
        button_more.clicked.connect(self.count_more)
        button_less.clicked.connect(self.count_less)

    def count_more(self):
        valor_actual = int(self.text.text())
        valor_actual = valor_actual + 1
        self.text.setText(str(valor_actual))

    def count_less(self):
        valor_actual = int(self.text.text())
        valor_actual = valor_actual - 1
        self.text.setText(str(valor_actual))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()



