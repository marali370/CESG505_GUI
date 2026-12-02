# build objects in the constructor (graphics, functionality, etc)
# but can break these steps into subfunctions to keep these things less messy

# grid will align the widget boxes

from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QFrame, QHBoxLayout, QVBoxLayout, QGridLayout, QPushButton


class CardApp(QFrame):

    def __init__(self):
        super().__init__()
        self.initUI()
        self.set_defaults()
        self.show()

    def initUI(self):
        self.resize(500, 200)
        self.move(300, 300)

        self.setWindowTitle('Business Card App')

        # add objects
        lyt = QGridLayout(self) # read dims from self

        # FIRST ROW
        LB_name = QLabel("Name:")
        lyt.addWidget(LB_name, 0, 0)

        LE_name = QLineEdit()
        lyt.addWidget(LE_name, 0, 1)

        # SECOND ROW
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 1, 0)

        LE_address = QLineEdit()
        lyt.addWidget(LE_address, 1, 1)

        # FOURTH ROW
        LB_zip = QLabel("Zip:")
        lyt.addWidget(LB_zip, 3, 0)

        LE_zip = QLineEdit()
        lyt.addWidget(LE_zip, 3, 1)

        # THIRD ROW
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 2, 0)

        LE_city = QLineEdit()
        lyt.addWidget(LE_city, 2, 1)

        # FIFTH ROW
        LB_phone = QLabel("Phone:")
        lyt.addWidget(LB_phone, 4, 0)

        LE_phone = QLineEdit()
        lyt.addWidget(LE_phone, 4, 1)

        PB_print = QPushButton("Print")
        lyt.addWidget(PB_print, 5, 0, 1, 2)

    def set_defaults(self):
        pass