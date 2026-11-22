# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6.QtCore import QProcess, QProcessEnvironment, QObject, Signal
from core.opt import Opt


class Launcher(QObject):
    stdout_ready = Signal(str)
    stderr_ready = Signal(str)
    process_finished = Signal()
    error_occurred = Signal(str)

    def __init__(self):
        super(Launcher, self).__init__()
        self.opt = Opt()

    def load(self, option: str, prefix: str, locale: str, is_wow64: bool, is_wayland: bool) -> None:
        self.run = QProcess()

        self.env = QProcessEnvironment.systemEnvironment()
        if self.opt.not_case_sensitivity():
            self.env.insert("WINEPREFIX", self.opt.get_path(prefix).lower())
        else:
            self.env.insert("WINEPREFIX", self.opt.get_path(prefix))

        if is_wow64:
            self.env.insert("WINEARCH", "wow64")
        if is_wayland:
            self.env.remove("DISPLAY")
        if locale != "System default":
            self.env.insert("LC_ALL", locale)

        self.run.setProcessEnvironment(self.env)

        self.run.readyReadStandardOutput.connect(self.handle_stdout)
        self.run.readyReadStandardError.connect(self.handle_stderr)
        self.run.finished.connect(self.handle_finished)
        self.run.errorOccurred.connect(self.handle_error)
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

    def handle_finished(self, exit_code: int, exit_status: object) -> None:
        if exit_status == QProcess.ExitStatus.NormalExit and exit_code != 0:
            self.error_occurred.emit(
                f"Wine exited with code {exit_code}."
            )
        self.process_finished.emit()

    def handle_error(self, error: QProcess.ProcessError) -> None:
        if error == QProcess.ProcessError.FailedToStart:
            self.error_occurred.emit(
                "Failed to start Wine."
            )
        else:
            self.error_occurred.emit(self.run.errorString())
        self.process_finished.emit()
