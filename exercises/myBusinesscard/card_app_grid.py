# build objects in the constructor (graphics, functionality, etc)
# but can break these steps into subfunctions to keep these things less messy

# grid will align the widget boxes

from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QFrame, QHBoxLayout, QVBoxLayout, QGridLayout, QPushButton, \
    QTextBrowser, QComboBox

from PyQt6.QtCore import QDate, QDateTime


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

        self.LE_name = QLineEdit()
        lyt.addWidget(self.LE_name, 0, 1)

        # SECOND ROW
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 1, 0)

        self.LE_address = QLineEdit()
        lyt.addWidget(self.LE_address, 1, 1)

        # FOURTH ROW
        LB_zip = QLabel("Zip:")
        lyt.addWidget(LB_zip, 3, 0)

        self.LE_zip = QLineEdit()
        lyt.addWidget(self.LE_zip, 3, 1)

        # THIRD ROW
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 2, 0)

        self.LE_city = QLineEdit()
        lyt.addWidget(self.LE_city, 2, 1)

        # FIFTH ROW
        LB_phone = QLabel("Phone:")
        lyt.addWidget(LB_phone, 4, 0)

        self.LE_phone = QLineEdit()
        lyt.addWidget(self.LE_phone, 4, 1)

        # SIXTH ROW
        LB_email = QLabel("Email:")
        lyt.addWidget(LB_email, 5, 0)

        self.LE_email = QLineEdit()
        lyt.addWidget(self.LE_email, 5, 1)

        # SEVENTH ROW
        LB_date = QLabel("Date:")
        lyt.addWidget(LB_date, 6, 0)

        self.LE_date = QComboBox()
        date = [str(day) for day in range(1, 32)]
        self.LE_date.addItems(date)
        lyt.addWidget(self.LE_date, 6, 1)

        # EIGHTH ROW
        LB_month = QLabel("Month:")
        lyt.addWidget(LB_month, 7, 0)

        self.LE_month = QComboBox()
        month = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
        self.LE_month.addItems(month)
        lyt.addWidget(self.LE_month, 7, 1)

        # NINTH ROW
        LB_year = QLabel("Year:")
        lyt.addWidget(LB_year, 8, 0)

        self.LE_year = QComboBox()
        year = [str(year) for year in range(1900, 2027)]
        self.LE_year.addItems(year)
        lyt.addWidget(self.LE_year, 8, 1)

        # TENTH ROW
        LB_age = QLabel("Age:")
        lyt.addWidget(LB_age, 9, 0)

        self.LE_age = QLineEdit()
        self.LE_age.setReadOnly(True)
        lyt.addWidget(self.LE_age, 9, 1)

        # add a viewer
        self.viewer = QTextBrowser()
        lyt.addWidget(self.viewer, 0, 2, 10, 1) # row, column, rows deep, columns wide

        # need push button to connect to widget
        PB_print = QPushButton("Print")
        lyt.addWidget(PB_print, 10, 0, 1, 2)

        #calculate print button to text entered
        PB_print.clicked.connect(self.on_print_clicked)
        self.LE_name.textEdited.connect(self.on_print_clicked) # could use textFinished could have to hit enter for it to update, better for calculations situations, etc
        self.LE_address.textEdited.connect(self.on_print_clicked)
        self.LE_city.textEdited.connect(self.on_print_clicked)
        self.LE_zip.textEdited.connect(self.on_print_clicked)
        self.LE_phone.textEdited.connect(self.on_print_clicked)
        self.LE_email.textEdited.connect(self.on_print_clicked)
        self.LE_age.textEdited.connect(self.on_print_clicked)

        # connect date to calculate_age
        self.LE_date.currentTextChanged.connect(self.calculate_age)
        self.LE_month.currentTextChanged.connect(self.calculate_age)
        self.LE_year.currentTextChanged.connect(self.calculate_age)


    def set_defaults(self):
        pass

    def on_print_clicked(self):
        # print("print button clicked") # test that button is actually being clicked
        """
        collect info from objects
        print it
        make all LE function self. so that the print function can access that information that is typed in
        """
        name = self.LE_name.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip = self.LE_zip.text()
        phone = self.LE_phone.text()
        email = self.LE_email.text()
        date = self.LE_date.currentText()
        month = self.LE_month.currentText()
        year = self.LE_year.currentText()
        age = self.LE_age.text()
        card = f"""
        Name:    {name}
        Address: {address}
        City:    {city}, {zip}
        Phone:   {phone}
        Email:   {email}
        Age:     {age}
        """
        # print(card)
        self.viewer.setText(card)

    def calculate_age(self):
        """
        To get this function, I entered this code before the age calculation edits and said that
        I wanted to calculate age using the Qt Datetime package and have the results show up in the
        viewer in the application rather than as a result in the console.
        :return:
        """
        # Get the selected date, month and year
        day = int(self.LE_date.currentText())
        month_name = self.LE_month.currentText()
        year = int(self.LE_year.currentText())

        # Convert month name into month number
        month = [
                    "January", "February", "March", "April",
                    "May", "June", "July", "August",
                    "September", "October", "November", "December"
                ].index(month_name) + 1

        # Create the date of birth
        dob = QDate(year, month, day)

        # Check whether the date is valid
        if not dob.isValid():
            print("Invalid date of birth!")
            return

        # Calculate age
        today = QDate.currentDate()
        age = dob.daysTo(today)

        # Convert days into years
        age = today.year() - dob.year()

        if (today.month(), today.day()) < (dob.month(), dob.day()):
            age -= 1

        self.LE_age.setText(str(age))