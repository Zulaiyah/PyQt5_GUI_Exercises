import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton


class GUI(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("My Toggle Button App")
        self.setGeometry(100, 100, 800, 600)

        self.button = QPushButton("Toggle!", self)
        self.button.setGeometry(350, 250, 100, 40)

        self.button.setCheckable(True)

        self.button.clicked.connect(self.change_color)

        self.button.setStyleSheet("background-color: cyan")

    def change_color(self):

        if self.button.isChecked():
            self.button.setStyleSheet("background-color: red")
            print("You just checked the push button")

        else:
            self.button.setStyleSheet("background-color: cyan")
            print("You just unchecked the push button")


if __name__ == '__main__':
    app = QApplication(sys.argv)

    gui = GUI()
    gui.show()

    sys.exit(app.exec_())