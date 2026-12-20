from PySide6.QtWidgets import QMainWindow, QLabel, QWidget, QHBoxLayout, QApplication
from PySide6.QtCore import Qt
from ball_selector_ui import Ui_MainWindow



class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()



        self.setupUi(self)

        self.setWindowTitle('My App')
        self.message = QLabel('Hello, World!')
        self.message.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # self.setCentralWidget(self.message)








app = QApplication([])
window = MainWindow()

window.show()

app.exec()