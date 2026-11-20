# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

import sys, os
os.environ["QT_QPA_PLATFORMTHEME"] = "kde"

from PySide6 import QtCore
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow
from core.opt import Opt
import resources_rc


def generate_config() -> None:
    opt = Opt()
    opt.generate_opt()

def load_qt_plugins() -> None:
    QtCore.QCoreApplication.addLibraryPath("/usr/lib/qt6/plugins")

def load_style(app: QApplication, style_path: str = ":/styles/style.qss") -> None:
    style_file = QtCore.QFile(style_path)
    if style_file.open(QtCore.QIODevice.OpenModeFlag.ReadOnly | QtCore.QIODevice.OpenModeFlag.Text):
        stylesheet = bytes(style_file.readAll()).decode("utf-8")
        app.setStyleSheet(stylesheet)
        style_file.close()

def main() -> int:
    generate_config()
    load_qt_plugins()

    app = QApplication(sys.argv)
    load_style(app)

    window = MainWindow()
    window.show()

    app.setQuitOnLastWindowClosed(False)
    return app.exec()

if __name__ == "__main__":
    sys.exit(main())
