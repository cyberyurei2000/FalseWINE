# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6 import QtCore
from PySide6.QtWidgets import QApplication
import sys
from ui.main_window import MainWindow
import resources_rc


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    style_file = QtCore.QFile(":/styles/style.qss")

    if style_file.open(QtCore.QIODevice.ReadOnly | QtCore.QIODevice.Text):
        stream = QtCore.QTextStream(style_file)
        app.setStyleSheet(stream.readAll())
        style_file.close()

    window.show()
    app.exec()

if __name__ == "__main__":
    main()
