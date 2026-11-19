# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6 import QtCore
from PySide6.QtWidgets import QApplication
import sys
from ui.main_window import MainWindow
from core.opt import Opt
import resources_rc


def main():
    opt = Opt()
    opt.generate_opt()

    app = QApplication(sys.argv)
    window = MainWindow()
    style_file = QtCore.QFile(":/styles/style.qss")

    if style_file.open(QtCore.QIODevice.OpenModeFlag.ReadOnly | QtCore.QIODevice.OpenModeFlag.Text):
        stylesheet = bytes(style_file.readAll()).decode("utf-8")
        app.setStyleSheet(stylesheet)
        style_file.close()

    window.show()
    app.setQuitOnLastWindowClosed(False)
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
