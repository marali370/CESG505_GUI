"""
author: Peter Mackenzie-Helnwein
created: Nov 13, 2019
modified: Dec 9, 2026
"""

from MyWidget1 import *
from MyWidget2 import *

from PyQt6.QtWidgets import QMainWindow, QFrame, QWidget, QVBoxLayout

class TheApp(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()
        self.show()

    def initUI(self):
        self.setWindowTitle("TheApp")

        widget = QWidget(self)

        self.w1 = MyWidget1(widget)
        self.w1.setFrameShape(QFrame.Shape.Panel)
        self.w1.setFrameShadow(QFrame.Shadow.Sunken)

        self.w2 = MyWidget2(widget)
        self.w2.setFrameShape(QFrame.Shape.Panel)
        self.w2.setFrameShadow(QFrame.Shadow.Sunken)

        lyt = QVBoxLayout(widget)
        lyt.addWidget(self.w1)
        lyt.addWidget(self.w2)
        lyt.setContentsMargins(6,6 ,6 ,6 )
        lyt.setSpacing(6)

        self.setCentralWidget(widget)

        self.w1.toggled.connect(self.on_button_toggled)

    def on_button_toggled(self):
        self.w2.toggleState()




if __name__ == '__main__':
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = TheApp()
    w.show()
    sys.exit(app.exec())