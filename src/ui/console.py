# Copyright (c) cyberyurei2000 2026-2027
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QFont, QTextCursor
from PySide6.QtWidgets import QWidget


class ConsoleWindow(QWidget):
    def __init__(self) -> None:
        super(ConsoleWindow, self).__init__()

        self.setWindowTitle("Console")
        self.setWindowIcon(QIcon(":/icons/icon.webp"))
        self.resize(640, 320)
        self.setWindowFlag(Qt.WindowType.WindowMinimizeButtonHint, False)

        layout = QtWidgets.QVBoxLayout()
        layout.setContentsMargins(1, 1, 1, 1)

        self.console = QtWidgets.QPlainTextEdit()
        self.console.setReadOnly(True)
        self.console.setFont(QFont("Monospace", 9))
        self.console.setMaximumBlockCount(5000)
        layout.addWidget(self.console)

        self.setLayout(layout)

    def append_output(self, text: str) -> None:
        self.console.moveCursor(QTextCursor.MoveOperation.End)
        self.console.insertPlainText(text)
