# Copyright (c) cyberyurei2000 2026-2027
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6 import QtWidgets
from PySide6.QtCore import Qt, QTimer, QUrl
from PySide6.QtGui import QIcon, QCloseEvent, QDesktopServices
from PySide6.QtWidgets import QMainWindow, QApplication, QWidget, QMessageBox, QStyle
from ui import about, console
from core import launcher, loader, opt
import resources_rc


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super(MainWindow, self).__init__()
        self._restarting = False
        self.launcher = launcher.Launcher()
        self.loader = loader.Loader()
        self.opt = opt.Opt()

        APP_ICON = QIcon(":/icons/icon.webp")

        # Window
        self.setWindowTitle("FalseWINE")
        self.setWindowIcon(APP_ICON)
        self.setFixedSize(540, 460)
        layout = QtWidgets.QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.proxy_style(self)

        # Menubar
        self.menu = self.menuBar()
        self.general_menu = self.menu.addMenu("Menu")
        self.general_menu.addAction("Edit configuration file", self.open_config)
        self.general_menu.addAction("Reload window", self.reload_gui)
        self.general_menu.addSeparator()
        self.general_menu.addAction("Exit", QApplication.quit)

        self.help_menu = self.menu.addMenu("Help")
        self.help_menu.addAction(APP_ICON, "About", self.show_about)

        # App
        self.prefix_lb = QtWidgets.QLabel("Select a wine prefix below:")
        self.prefix_tb = QtWidgets.QTableWidget()
        self.prefix_tb.setColumnCount(2)
        self.prefix_tb.setHorizontalHeaderLabels(["Prefix", "Description"])
        self.prefix_tb.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows)
        self.prefix_tb.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        self.prefix_tb.setSelectionMode(QtWidgets.QAbstractItemView.SelectionMode.SingleSelection)
        self.prefix_tb.verticalHeader().setVisible(False)
        self.prefix_tb.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.ResizeToContents)
        self.prefix_tb.horizontalHeader().setSectionResizeMode(1, QtWidgets.QHeaderView.ResizeMode.Stretch)

        self.generate_rows(self.prefix_tb)
        layout.addWidget(self.prefix_lb)
        layout.addWidget(self.prefix_tb)

        # Options
        self.options_box = QtWidgets.QTabWidget()
        layout.addWidget(self.options_box)

        self.general_tab = QWidget()
        self.general_opt = QtWidgets.QFormLayout()
        self.general_tab.setLayout(self.general_opt)

        self.path_fd_layout = QtWidgets.QHBoxLayout()

        self.path_fd = QtWidgets.QLineEdit()
        self.path_fd.setReadOnly(True)
        self.show_path(self.path_fd, self.prefix_tb)
        self.path_fd.setSizePolicy(
            QtWidgets.QSizePolicy.Policy.Expanding,
            QtWidgets.QSizePolicy.Policy.Fixed
        )
        self.path_fd_layout.addWidget(self.path_fd)

        self.browse_btn = QtWidgets.QPushButton("Browse prefix")
        self.browse_btn.setIcon(QIcon.fromTheme("folder-open"))
        self.browse_btn.clicked.connect(
            lambda checked=False: self.open_explorer(
                self.get_prefix(self.prefix_tb)
            )
        )
        self.path_fd_layout.addWidget(self.browse_btn)

        self.general_opt.addRow("Prefix path: ", self.path_fd_layout)

        self.run_ch = QtWidgets.QComboBox()
        self.run_ch.setObjectName("run_ch")
        self.run_ch.addItems(self.opt.get_shortcuts())
        self.run_ch.setEditable(True)
        self.run_ch.setSizePolicy(
            QtWidgets.QSizePolicy.Policy.Expanding,
            QtWidgets.QSizePolicy.Policy.Fixed
        )
        self.general_opt.addRow("Application: ", self.run_ch)

        self.mode_ch = QtWidgets.QComboBox()
        self.mode_ch.addItems(["64-bit", "32-bit (WOW64)"])
        self.mode_ch.setSizePolicy(
            QtWidgets.QSizePolicy.Policy.Expanding,
            QtWidgets.QSizePolicy.Policy.Fixed
        )
        self.general_opt.addRow("Mode: ", self.mode_ch)

        self.options_box.addTab(self.general_tab, "Options")

        self.advanced_tab = QWidget()
        self.advanced_opt = QtWidgets.QFormLayout()
        self.advanced_tab.setLayout(self.advanced_opt)

        self.locale_ch = QtWidgets.QComboBox()
        self.locale_ch.addItems(self.loader.get_cjk_locale())
        self.locale_ch.setSizePolicy(
            QtWidgets.QSizePolicy.Policy.Expanding,
            QtWidgets.QSizePolicy.Policy.Fixed
        )
        self.advanced_opt.addRow("Locale (CJK): ", self.locale_ch)

        self.display_ch = QtWidgets.QComboBox()
        self.display_ch.addItems(["Default", "Wayland"])
        self.display_ch.setSizePolicy(
            QtWidgets.QSizePolicy.Policy.Expanding,
            QtWidgets.QSizePolicy.Policy.Fixed
        )
        self.advanced_opt.addRow("Display: ", self.display_ch)

        self.dll_fd = QtWidgets.QLineEdit()
        self.dll_fd.setSizePolicy(
            QtWidgets.QSizePolicy.Policy.Expanding,
            QtWidgets.QSizePolicy.Policy.Fixed
        )
        self.advanced_opt.addRow("DLL overrides: ", self.dll_fd)

        self.console_chk = QtWidgets.QCheckBox("Show console")
        self.advanced_opt.addRow(self.console_chk)

        self.options_box.addTab(self.advanced_tab, "Advanced")

        # Run
        self.run_layout = QtWidgets.QHBoxLayout()

        self.sysinfo = QtWidgets.QHBoxLayout()
        self.sysinfo.setSpacing(4)

        self.sys_ico = QtWidgets.QLabel()
        self.sys_ico.setPixmap(QIcon(":/icons/sys_icon.png").pixmap(18,18))
        self.sys_ver = QtWidgets.QLabel(f"<strong>OS: </strong>{self.loader.get_sys()}")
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
        self.run_btn.setIcon(QIcon.fromTheme("debug-run"))
        self.run_btn.clicked.connect(
            lambda checked=False: self.launch_wine(
                self.run_ch.currentText(),
                self.get_prefix(self.prefix_tb),
                self.get_formated_locale(self.locale_ch.currentText()),
                self.mode_ch.currentIndex(),
                self.display_ch.currentIndex(),
                self.console_chk.isChecked(),
                self.dll_fd.text()
            )
        )
        self.run_btn.setSizePolicy(
            QtWidgets.QSizePolicy.Policy.Expanding,
            QtWidgets.QSizePolicy.Policy.Fixed
        )

        self.run_layout.addLayout(self.sysinfo, 0)
        self.run_layout.addWidget(self.run_btn, 1)

        layout.addLayout(self.run_layout)
        if self.opt.is_empty() or not self.loader.is_wine():
            self.run_btn.setEnabled(False)
            self.browse_btn.setEnabled(False)

            if not self.loader.is_wine():
                self.run_btn.setText("ERROR: Wine not installed!")
            else:
                self.run_btn.setText("ERROR: Prefixes not found!")

        # Event
        self.prefix_tb.currentItemChanged.connect(
            lambda checked=False: self.show_path(self.path_fd, self.prefix_tb)
        )

        # Layout
        self.widget = QWidget()
        self.widget.setLayout(layout)
        self.setCentralWidget(self.widget)

    def launch_wine(
        self, option: str, prefix: str, locale: str, is_wow64: int, is_wayland: int, is_console: bool, dllover: str
    ) -> None:
        if option == "":
            QMessageBox.critical(self,
                "No executable specified",
                "Please add the executable path in the Application field."
            )
        else:
            if is_console:
                self.console_window = console.ConsoleWindow()
                self.console_window.show()
                self.console_window.raise_()
                self.console_window.activateWindow()
                self.console_window.console.clear()

                self.launcher.stdout_ready.connect(self.console_window.append_output)
                self.launcher.stderr_ready.connect(self.console_window.append_output)

            self.run_btn.setEnabled(False)
            if option[:2].casefold() == "C:".casefold():
                self.run_btn.setText(f"Running {self.opt.format_path(option)}...")
            else:
                self.run_btn.setText(f"Running {option}...")

            def on_error(message: str):
                QMessageBox.critical(self,
                    "Failed to run application",
                    f"Could not run '{option}' with Wine in prefix '{prefix}'.\n"
                    f"{message}"
                )

            def on_finished():
                try:
                    self.launcher.process_finished.disconnect(on_finished)
                    self.launcher.error_occurred.disconnect(on_error)
                    if is_console:
                        self.launcher.stdout_ready.disconnect(self.console_window.append_output)
                        self.launcher.stderr_ready.disconnect(self.console_window.append_output)
                except (RuntimeError, TypeError):
                    pass

                self.run_btn.setEnabled(True)
                self.run_btn.setText("Run")
                if is_console:
                    self.console_window.close()

            self.launcher.error_occurred.connect(on_error)
            self.launcher.process_finished.connect(on_finished)
            self.launcher.load(option, prefix, locale, is_wow64, is_wayland, dllover)

    def show_about(self) -> None:
        self.about_window = about.AboutWindow()
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()

    def open_config(self) -> None:
        if self.loader.is_linux():
            QDesktopServices.openUrl(QUrl.fromLocalFile(self.opt.get_config()))
        else:
            self.launcher.load_config_bsd(self.opt.get_config())

    def open_explorer(self, prefix: str) -> None:
        if self.opt.not_case_sensitivity():
            path = self.opt.get_path(prefix.lower())
        else:
            path = self.opt.get_path(prefix)

        success = QDesktopServices.openUrl(QUrl.fromLocalFile(path))
        if not success:
            QMessageBox.critical(self,
                "Failed to open file explorer",
                f"Could not open the file explorer in the {prefix} directory."
            )

    def proxy_style(self, app: QMainWindow, h: int = 20, v: int = 8):
        style = app.style()
        orig = style.pixelMetric

        def patched(metric: QStyle.PixelMetric, option: QtWidgets.QStyleOption = None, widget: QWidget = None):
            if metric == QStyle.PixelMetric.PM_MenuBarHMargin:
                return h
            if metric == QStyle.PixelMetric.PM_MenuBarVMargin:
                return v
            return orig(metric, option, widget)

        style.pixelMetric = patched

    def get_formated_locale(self, locale: str) -> str:
        if locale != "System default":
            lang_code = locale.split('(')[1].rstrip(')')
            lang, country = lang_code.split("_")

            if self.loader.is_linux():
                return f"{lang}_{country.upper()}.utf8"
            else:
                return f"{lang}_{country.upper()}.UTF8"
        else:
            return "System default"

    def get_prefix(self, table: QtWidgets.QTableWidget) -> str:
        return table.item(table.currentRow(), 0).text()

    def show_path(self, input: QtWidgets.QLineEdit, table: QtWidgets.QTableWidget) -> None:
        if not self.opt.is_empty():
            input.setText(self.opt.get_path(self.get_prefix(table)))

    def generate_rows(self, table: QtWidgets.QTableWidget) -> None:
        prefixes_len = self.opt.get_prefix_len()

        table.setRowCount(prefixes_len)
        table.selectRow(0)
        for n in range(prefixes_len):
            table.setItem(n, 0, QtWidgets.QTableWidgetItem(self.opt.get_prefix_name(n)))
            table.setItem(n, 1, QtWidgets.QTableWidgetItem(self.opt.get_prefix_desc(n)))

    def create_new_window(self):
        new_window = MainWindow()
        new_window.show()
        self.deleteLater()

    def reload_gui(self):
        self._restarting = True
        self.close()
        QTimer.singleShot(100, self.create_new_window)

    def closeEvent(self, event: QCloseEvent):
        if not self._restarting:
            QApplication.quit()
        super().closeEvent(event)
