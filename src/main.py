# Copyright (c) cyberyurei2000 2026-2027
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6 import QtCore
from PySide6.QtWidgets import QApplication
import os, sys
from ui.main_window import MainWindow
from core.opt import Opt
import resources_rc


def generate_config() -> None:
    opt = Opt()
    opt.generate_opt()

def load_style(app: QApplication, style_path: str = ":/styles/style.qss") -> None:
    style_file = QtCore.QFile(style_path)
    if style_file.open(QtCore.QIODevice.OpenModeFlag.ReadOnly | QtCore.QIODevice.OpenModeFlag.Text):
        stylesheet = bytes(style_file.readAll()).decode("utf-8")
        app.setStyleSheet(stylesheet)
        style_file.close()

def main() -> int:
    generate_config()

    app = QApplication(sys.argv)
    load_style(app)

    window = MainWindow()
    window.show()

    app.setQuitOnLastWindowClosed(False)
    return app.exec()

if __name__ == "__main__":
    if os.geteuid() == 0:
        raise PermissionError("FalseWINE does not support running as root!")
    else:
        sys.exit(main())
