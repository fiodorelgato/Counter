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
        button = QPushButton("Add one")
        button.setFixedSize(120, 40)
        button.setStyleSheet(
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
        self.text = QLabel("0")
        font = self.text.font()
        font.setPointSize(30)
        self.text.setFont(font)
        layout.addWidget(self.text, alignment=Qt.AlignCenter)
        layout.addWidget(button, alignment=Qt.AlignCenter)
        button.clicked.connect(self.count)

    def count(self):
        valor_actual = int(self.text.text())
        valor_actual = valor_actual + 1
        self.text.setText(str(valor_actual))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()



