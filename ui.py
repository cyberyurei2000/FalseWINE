# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QPixmap, QFont, QTextCursor
from PySide6.QtWidgets import QMainWindow, QWidget
import os
from loader import Loader

class AboutWindow(QWidget):
    def __init__(self) -> None:
        super(AboutWindow, self).__init__()

        self.setWindowTitle("About FalseWINE")
        self.setWindowIcon(QIcon(os.path.join(os.path.dirname(__file__), "./assets/icon.png")))
        self.setFixedSize(321, 291)
        self.setWindowFlag(Qt.WindowMinimizeButtonHint, False)

        layout = QtWidgets.QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.banner_pic = QPixmap("./assets/app_banner.webp")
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

        self.version = QtWidgets.QLabel("Version 1.00-alpha")
        self.version.setObjectName("version")
        layout.addWidget(self.version)

        self.copyright = QtWidgets.QLabel("Copyright 2026 © cyber_yurei2000")
        self.copyright.setObjectName("copyright")
        layout.addWidget(self.copyright)

        self.build = QtWidgets.QLabel("Built with Python 3.14 and Qt 6.12.\n")
        self.build.setObjectName("build")
        layout.addWidget(self.build)

        self.license = QtWidgets.QLabel("\nThis application is licensed under the <strong>BSD 3-Clause " \
        "License</strong>. Check the license for more details.")
        self.license.setObjectName("license")
        self.license.setWordWrap(True)
        layout.addWidget(self.license)

        self.close_btn = QtWidgets.QPushButton("Close")
        self.close_btn.setObjectName("close_btn")
        self.close_btn.clicked.connect(self.close)
        layout.addWidget(self.close_btn)

        self.setLayout(layout)


class ConsoleWindow(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Console")
        self.setWindowIcon(QIcon(os.path.join(os.path.dirname(__file__), "./assets/icon.png")))
        self.resize(640, 320)
        self.setWindowFlag(Qt.WindowMinimizeButtonHint, False)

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


class PrefixWindow(QWidget):
    def __init__(self) -> None:
        super(PrefixWindow, self).__init__()

        self.setWindowTitle("Generating wine prefixes")
        self.setWindowIcon(QIcon(os.path.join(os.path.dirname(__file__), "./assets/icon.png")))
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


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super(MainWindow, self).__init__()

        # Window
        self.setWindowTitle("FalseWINE")
        self.setWindowIcon(QIcon(os.path.join(os.path.dirname(__file__), "./assets/icon.png")))
        self.setFixedSize(520, 400)
        layout = QtWidgets.QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # Menubar
        self.menu = self.menuBar()
        self.file_menu = self.menu.addMenu("Menu")
        self.file_menu.addAction("Recreate wine prefixes", self.show_prefix)
        self.file_menu.addSeparator()
        self.file_menu.addAction("Exit", quit)

        self.help_menu = self.menu.addMenu("Help")
        self.help_menu.addAction(QIcon(os.path.join(os.path.dirname(__file__), "./assets/icon.png")), "About", self.show_about)

        # App
        self.system = QtWidgets.QLabel(self.get_system())
        layout.addWidget(self.system)

        self.prefix_lb = QtWidgets.QLabel("Select a wine prefix below:")
        self.prefix_tb = QtWidgets.QTableWidget()
        self.prefix_tb.setColumnCount(2)
        self.prefix_tb.setRowCount(3)
        self.prefix_tb.selectRow(0)
        self.prefix_tb.setHorizontalHeaderLabels(["Prefix", "Description"])
        self.prefix_tb.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.prefix_tb.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.prefix_tb.setSelectionMode(QtWidgets.QAbstractItemView.SingleSelection)
        self.prefix_tb.verticalHeader().setVisible(False)
        self.prefix_tb.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeToContents)
        self.prefix_tb.horizontalHeader().setSectionResizeMode(1, QtWidgets.QHeaderView.Stretch)

        self.prefix_tb.setItem(0, 0, QtWidgets.QTableWidgetItem("Default"))
        self.prefix_tb.setItem(0, 1, QtWidgets.QTableWidgetItem("The default Wine prefix, based on Windows 10"))
        self.prefix_tb.setItem(1, 0, QtWidgets.QTableWidgetItem("Classic"))
        self.prefix_tb.setItem(1, 1, QtWidgets.QTableWidgetItem("For running old 2000s software, based on Windows XP"))
        self.prefix_tb.setItem(2, 0, QtWidgets.QTableWidgetItem("Ancient"))
        self.prefix_tb.setItem(2, 1, QtWidgets.QTableWidgetItem("For running old 90s and early 2000s software, based on Windows ME"))
        layout.addWidget(self.prefix_lb)
        layout.addWidget(self.prefix_tb)

        # Options
        self.options_box = QtWidgets.QGroupBox("Options")
        layout.addWidget(self.options_box)

        self.options = QtWidgets.QFormLayout()
        self.options_box.setLayout(self.options)

        self.locale_ch = QtWidgets.QComboBox()
        self.locale_ch.addItems(["System default", "Japanese (ja_JP)"])
        self.options.addRow("Locale: ", self.locale_ch)

        self.run_ch = QtWidgets.QComboBox()
        self.run_ch.addItems(["explorer.exe", "wineconsole", "winecfg"])
        self.run_ch.setEditable(True)
        self.options.addRow("Application: ", self.run_ch)

        self.options_chk_layout = QtWidgets.QHBoxLayout()

        self.wow64_chk = QtWidgets.QCheckBox("Enable WOW64")
        self.options_chk_layout.addWidget(self.wow64_chk)
        self.console_chk = QtWidgets.QCheckBox("Show console")
        self.options_chk_layout.addWidget(self.console_chk)

        self.options.addRow(self.options_chk_layout)

        # Run
        self.run_btn = QtWidgets.QPushButton("Run")
        self.run_btn.clicked.connect(
            lambda checked=False: self.launch_wine(
                self.run_ch.currentText(),
                self.prefix_tb.item(self.prefix_tb.currentRow(), 0).text().lower(),
                self.locale_ch.currentIndex(),
                self.wow64_chk.isChecked(),
                self.console_chk.isChecked()
            )
        )
        layout.addWidget(self.run_btn)

        # Layout
        self.setLayout(layout)

        self.widget = QWidget()
        self.widget.setLayout(layout)
        self.setCentralWidget(self.widget)

    def launch_wine(self, option:str, prefix:str, locale:int, is_wow64:bool, is_console:bool) -> None:
        self.loader = Loader()
        if is_console:
            self.console_window = ConsoleWindow()
            self.console_window.show()
            self.console_window.raise_()
            self.console_window.activateWindow()
            self.console_window.console.clear()

            self.loader.stdout_ready.connect(self.console_window.append_output)
            self.loader.stderr_ready.connect(self.console_window.append_output)

        self.run_btn.setEnabled(False)
        self.run_btn.setText(f"Running {self.run_ch.currentText()}...")
        def on_finished():
            self.run_btn.setEnabled(True)
            self.run_btn.setText("Run")
            if is_console:
                self.console_window.close()
        self.loader.process_finished.connect(on_finished)

        self.loader.load(option, prefix, locale, is_wow64)

    def show_about(self) -> None:
        self.about_window = AboutWindow()
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()

    def show_prefix(self) -> None:
        self.prefix_window = PrefixWindow()
        self.prefix_window.show()
        self.prefix_window.raise_()
        self.prefix_window.activateWindow()

    def get_system(self) -> str:
        self.loader = Loader()
        return self.loader.get_system()

    def is_kde(self) -> bool:
        self.loader = Loader()
        return self.loader.is_kde()
