# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QMainWindow, QApplication, QWidget
from ui import about, console, prefix
from core import launcher, loader, opt
import resources_rc


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super(MainWindow, self).__init__()
        self.launcher = launcher.Launcher()
        self.loader = loader.Loader()
        self.opt = opt.Opt()

        # Window
        self.setWindowTitle("FalseWINE")
        self.setWindowIcon(QIcon(":/icons/icon.png"))
        self.setFixedSize(540, 420)
        layout = QtWidgets.QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # Menubar
        self.menu = self.menuBar()
        self.file_menu = self.menu.addMenu("Menu")
        self.file_menu.addAction("Recreate wine prefixes", self.show_prefix)
        self.file_menu.addSeparator()
        self.file_menu.addAction("Exit", QApplication.quit)

        self.help_menu = self.menu.addMenu("Help")
        self.help_menu.addAction(QIcon(":/icons/icon.png"), "About", self.show_about)

        # App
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

        self.run_ch = QtWidgets.QComboBox()
        self.run_ch.addItems(["explorer.exe", "wineconsole", "winecfg"])
        self.run_ch.setEditable(True)
        self.options.addRow("Application: ", self.run_ch)

        self.locale_ch = QtWidgets.QComboBox()
        self.locale_ch.addItems(self.loader.get_cjk_locale())
        self.options.addRow("Locale: ", self.locale_ch)

        self.options_chk_layout = QtWidgets.QHBoxLayout()
        self.options_chk_layout.setSpacing(30)

        self.wow64_chk = QtWidgets.QCheckBox("Enable WOW64")
        self.wayld_chk = QtWidgets.QCheckBox("Enable Wayland Driver")
        self.console_chk = QtWidgets.QCheckBox("Show console")

        self.options_chk_layout.addWidget(self.wow64_chk)
        self.options_chk_layout.addWidget(self.wayld_chk)
        self.options_chk_layout.addWidget(self.console_chk)

        self.options_chk_layout.addStretch()
        self.options.addRow(self.options_chk_layout)

        # Run
        self.run_layout = QtWidgets.QHBoxLayout()

        self.sysinfo = QtWidgets.QHBoxLayout()
        self.sysinfo.setSpacing(4)

        self.sys_ico = QtWidgets.QLabel()
        self.sys_ico.setPixmap(QIcon(":/icons/sys_icon.png").pixmap(18,18))
        self.sys_ver = QtWidgets.QLabel(f"<strong>System: </strong>{self.loader.get_sys()}")
        self.sys_vl = QtWidgets.QLabel("|")
        self.wine_ico = QtWidgets.QLabel()
        self.wine_ico.setPixmap(QIcon(":/icons/wine_icon.png").pixmap(18,18))
        self.wine_ver = QtWidgets.QLabel(f"<strong>Wine: </strong>{self.loader.get_winever()}")

        self.sysinfo.addWidget(self.sys_ico)
        self.sysinfo.addWidget(self.sys_ver)
        self.sysinfo.addWidget(self.sys_vl)
        self.sysinfo.addWidget(self.wine_ico)
        self.sysinfo.addWidget(self.wine_ver)
        self.sysinfo.addStretch()

        self.run_btn = QtWidgets.QPushButton("Run")
        self.run_btn.setObjectName("run_btn")
        self.run_btn.clicked.connect(
            lambda checked=False: self.launch_wine(
                self.run_ch.currentText(),
                self.prefix_tb.item(self.prefix_tb.currentRow(), 0).text().lower(),
                self.get_formated_locale(self.locale_ch.currentText()),
                self.wow64_chk.isChecked(),
                self.console_chk.isChecked()
            )
        )
        self.run_btn.setSizePolicy(
            QtWidgets.QSizePolicy.Expanding,
            QtWidgets.QSizePolicy.Fixed
        )

        self.run_layout.addLayout(self.sysinfo, 0)
        self.run_layout.addWidget(self.run_btn, 1)

        layout.addLayout(self.run_layout)
        if not self.loader.is_wine():
            self.run_btn.setEnabled(False)
            self.run_btn.setText("ERROR: Wine not installed")

        # Layout
        self.setLayout(layout)

        self.widget = QWidget()
        self.widget.setLayout(layout)
        self.setCentralWidget(self.widget)

    def launch_wine(self, option:str, prefix:str, locale:str, is_wow64:bool, is_console:bool) -> None:
        if is_console:
            self.console_window = console.ConsoleWindow()
            self.console_window.show()
            self.console_window.raise_()
            self.console_window.activateWindow()
            self.console_window.console.clear()

            self.launcher.stdout_ready.connect(self.console_window.append_output)
            self.launcher.stderr_ready.connect(self.console_window.append_output)

        self.run_btn.setEnabled(False)
        self.run_btn.setText(f"Running {self.run_ch.currentText()}...")
        def on_finished():
            self.run_btn.setEnabled(True)
            self.run_btn.setText("Run")
            if is_console:
                self.console_window.close()
        self.launcher.process_finished.connect(on_finished)

        self.launcher.load(option, prefix, locale, is_wow64)

    def show_about(self) -> None:
        self.about_window = about.AboutWindow()
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()

    def show_prefix(self) -> None:
        self.prefix_window = prefix.PrefixWindow()
        self.prefix_window.show()
        self.prefix_window.raise_()
        self.prefix_window.activateWindow()

    def get_formated_locale(self, locale:str) -> str:
        if locale != "System default":
            lang_code = locale.split('(')[1].rstrip(')')
            lang, country = lang_code.split("_")

            if self.loader.is_linux():
                return f"{lang}_{country.upper()}.utf8"
            else:
                return f"{lang}_{country.upper()}.UTF8"
        else:
            return "System default"
