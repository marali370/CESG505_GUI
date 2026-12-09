"""
author: Peter Mackenzie-Helnwein
created: Nov 13, 2019
modified: Dec 9, 2026
"""
import sys
from PyQt6.QtWidgets import QApplication

from TheApp import *

def main():
    app = QApplication(sys.argv)
    w = TheApp()
    w.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()