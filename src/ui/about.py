# Copyright (c) cyberyurei2000 2026-2027
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtWidgets import QWidget
from core.loader import Loader


class AboutWindow(QWidget):
    def __init__(self) -> None:
        super(AboutWindow, self).__init__()

        self.loader = Loader()

        self.setWindowTitle("About FalseWINE")
        self.setWindowIcon(QIcon(":/icons/icon.webp"))
        self.setFixedSize(321, 321)
        self.setWindowFlag(Qt.WindowType.WindowMinimizeButtonHint, False)

        layout = QtWidgets.QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 5)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.banner_pic = QPixmap(":/images/banner.webp")
        self.banner = QtWidgets.QLabel(self)
        self.banner.setPixmap(self.banner_pic)
        layout.addWidget(self.banner)

        self.title = QtWidgets.QLabel("FalseWINE")
        self.title.setObjectName("title")
        layout.addWidget(self.title)

        self.line = QtWidgets.QFrame()
        self.line.setFrameShape(QtWidgets.QFrame.Shape.HLine)
        self.line.setFrameShadow(QtWidgets.QFrame.Shadow.Sunken)
        self.line.setObjectName("separator")
        layout.addWidget(self.line)

        self.version = QtWidgets.QLabel("Version 1.00a")
        self.version.setObjectName("version")
        layout.addWidget(self.version)

        self.copyright = QtWidgets.QLabel("© 2026-2027 cyber_yurei2000")
        self.copyright.setObjectName("copyright")
        layout.addWidget(self.copyright)

        self.build = QtWidgets.QLabel(f"Built with Python {self.loader.get_pyver()} and Qt {self.loader.get_qtver()}.\n")
        self.build.setObjectName("build")
        layout.addWidget(self.build)

        self.license = QtWidgets.QLabel("\nThis application is free software released as-is under the " \
        "<strong>BSD 3-Clause License</strong>. Check the license for more details.")
        self.license.setObjectName("license")
        self.license.setWordWrap(True)
        layout.addWidget(self.license)

        layout.addStretch()
        self.close_btn = QtWidgets.QPushButton("Close")
        self.close_btn.setObjectName("close_btn")
        self.close_btn.clicked.connect(self.close)
        layout.addWidget(self.close_btn)

        self.setLayout(layout)
