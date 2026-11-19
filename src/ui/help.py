# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6 import QtWidgets
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget, QTextBrowser
import resources_rc


class HelpWindow(QWidget):
    def __init__(self) -> None:
        super(HelpWindow, self).__init__()

        self.setWindowTitle("Help for FalseWINE")
        self.setWindowIcon(QIcon(":/icons/icon.png"))
        self.setFixedSize(500, 400)
        self.setWindowFlag(Qt.WindowType.WindowMinimizeButtonHint, False)

        layout = QtWidgets.QVBoxLayout()
        #layout.setContentsMargins(0, 0, 0, 0)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.browser = QTextBrowser()
        self.browser.setSource(QUrl("qrc:/html/help.html"))
        layout.addWidget(self.browser)

        self.setLayout(layout)
