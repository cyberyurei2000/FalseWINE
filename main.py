# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6.QtWidgets import QApplication
import sys
from ui import MainWindow

def main():
    app = QApplication(sys.argv)
    window = MainWindow()

    with open("./assets/style.qss", "r", encoding="utf-8") as f:
        style_sheet = f.read()
        app.setStyleSheet(style_sheet)

    window.show()
    app.exec()

if __name__ == "__main__":
    main()
