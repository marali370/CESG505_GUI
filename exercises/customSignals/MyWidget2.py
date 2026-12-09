from PyQt6.QtWidgets import QCheckBox, QHBoxLayout, QLabel, QFrame

class MyWidget2(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()

    def initUI(self):
        self.checkBox = QCheckBox()
        lyt = QHBoxLayout(self)
        lyt.addWidget(QLabel("Current status"))
        lyt.addWidget(self.checkBox)

    def toggleState(self):
        self.checkBox.setChecked(not self.checkBox.isChecked())


if __name__ == '__main__':
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = MyWidget2()
    w.show()
    sys.exit(app.exec())