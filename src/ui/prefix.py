# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QFont
from PySide6.QtWidgets import QWidget


class PrefixWindow(QWidget):
    def __init__(self) -> None:
        super(PrefixWindow, self).__init__()

        self.setWindowTitle("Generating wine prefixes")
        self.setWindowIcon(QIcon(":/icons/icon.png"))
        self.setFixedSize(421, 291)
        self.setWindowFlag(Qt.WindowMinimizeButtonHint, False)

        layout = QtWidgets.QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.status = QtWidgets.QLabel("Generating wine prefixes...")
        layout.addWidget(self.status)

        self.line = QtWidgets.QFrame()
        self.line.setFrameShape(QtWidgets.QFrame.Shape.HLine)
        self.line.setFrameShadow(QtWidgets.QFrame.Shadow.Sunken)
        layout.addWidget(self.line)

        self.progress_lb = QtWidgets.QLabel("Progress")
        layout.addWidget(self.progress_lb)

        self.progress = QtWidgets.QHBoxLayout()
        self.progress_bar = QtWidgets.QProgressBar()
        self.progress_per = QtWidgets.QLabel("0/3")
        self.progress.addWidget(self.progress_bar)
        self.progress.addWidget(self.progress_per)
        layout.addLayout(self.progress)

        self.console_lb = QtWidgets.QLabel("Console:")
        layout.addWidget(self.console_lb)

        self.console = QtWidgets.QPlainTextEdit()
        self.console.setReadOnly(True)
        self.console.setFont(QFont("Monospace", 9))
        self.console.setMaximumBlockCount(5000)
        layout.addWidget(self.console)

        self.generate_btn = QtWidgets.QPushButton("Close")
        layout.addWidget(self.generate_btn)

        self.setLayout(layout)
