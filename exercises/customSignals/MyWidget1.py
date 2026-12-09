from PyQt6.QtWidgets import QFrame, QPushButton, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt, pyqtSignal


class MyWidget1(QFrame):

    toggled = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()

    def initUI(self):
        self.btn = QPushButton("toggle state")
        lbl = QLabel("Toggle checkbox")
        lbl.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        lyt = QVBoxLayout(self)
        lyt.addWidget(lbl)
        lyt.addWidget(self.btn)

        self.btn.clicked.connect(self.on_button_clicked)

    def on_button_clicked(self):
        self.toggled.emit()


if __name__ == '__main__':
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = MyWidget1()
    w.show()
    sys.exit(app.exec())