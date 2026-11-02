# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6.QtCore import QProcess, QProcessEnvironment, QObject, Signal
import getpass


class Launcher(QObject):
    stdout_ready = Signal(str)
    stderr_ready = Signal(str)
    process_finished = Signal()

    def __init__(self):
        super(Launcher, self).__init__()

    def load(self, option:str, prefix:str, locale:str, is_wow64:bool) -> None:
        self.run = QProcess()

        self.env = QProcessEnvironment.systemEnvironment()
        self.env.insert("WINEPREFIX", f"/home/{getpass.getuser()}/.local/share/wine/{prefix}")
        if is_wow64:
            self.env.insert("WINEARCH", "wow64")
        if locale != "System default":
            self.env.insert("LC_ALL", locale)

        self.run.setProcessEnvironment(self.env)

        self.run.readyReadStandardOutput.connect(self.handle_stdout)
        self.run.readyReadStandardError.connect(self.handle_stderr)
        self.run.finished.connect(self.handle_finished)
        self.run.start("wine", [option])

    def handle_stdout(self) -> None:
        self.data_out = self.run.readAllStandardOutput()
        self.text_out = self.data_out.data().decode("utf-8", errors="replace")
        if self.text_out:
            self.stdout_ready.emit(self.text_out)

    def handle_stderr(self) -> None:
        self.data_err = self.run.readAllStandardError()
        self.text_err = self.data_err.data().decode("utf-8", errors="replace")
        if self.text_err:
            self.stderr_ready.emit(self.text_err)

    def handle_finished(self, exit_code:int, exit_status:object) -> None:
        self.process_finished.emit()
