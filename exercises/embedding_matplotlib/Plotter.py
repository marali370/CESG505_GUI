from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton
from matplotlib.backends.backend_qtagg import FigureCanvas
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT as NavigationToolbar
from matplotlib.figure import Figure


class Plotter(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        self._canvas = FigureCanvas(Figure(figsize=(5, 3)))
        self._ax = self._canvas.figure.subplots()
        layout.addWidget(self._canvas)
        layout.addWidget(NavigationToolbar(self._canvas, self))

        layout.addWidget(QPushButton("Export to PNG"))

    def plot(self, x, y, style='-', **kwargs):
        return self._ax.plot(x, y, style, **kwargs)

    def new_timer(self, seconds):
        return self._canvas.new_timer(seconds)

