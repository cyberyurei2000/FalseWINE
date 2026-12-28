# Copyright (c) cyberyurei2000 2026-2027
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6.QtCore import QProcess, QProcessEnvironment, QObject, Signal
from core.loader import Loader
from core.opt import Opt


class Launcher(QObject):
    stdout_ready = Signal(str)
    stderr_ready = Signal(str)
    process_finished = Signal()
    error_occurred = Signal(str)

    def __init__(self):
        super(Launcher, self).__init__()
        self.opt = Opt()
        self.loader = Loader()

    def load(self, option: str, prefix: str, locale: str, is_wow64: int, is_wayland: int, dllover: str) -> None:
        self.run = QProcess()

        env = QProcessEnvironment.systemEnvironment()
        env.insert("WINEPREFIX", self.opt.get_path(prefix))

        if is_wow64 == 1:
            env.insert("WINEARCH", "wow64")
        if dllover != "":
            env.insert("WINEDLLOVERRIDES", dllover)
        if is_wayland == 1:
            env.remove("DISPLAY")
        if locale != "System default":
            env.insert("LC_ALL", locale)

        self.run.setProcessEnvironment(env)

        self.run.readyReadStandardOutput.connect(self.handle_stdout)
        self.run.readyReadStandardError.connect(self.handle_stderr)
        self.run.finished.connect(self.handle_finished)
        self.run.errorOccurred.connect(self.handle_error)
        if self.loader.is_linux():
            self.run.start("wine", [option])
        else:
            self.run.start("wine64.bin", [option])

    def handle_stdout(self) -> None:
        data_out = self.run.readAllStandardOutput()
        text_out = data_out.data().decode("utf-8", errors="replace")
        if text_out:
            self.stdout_ready.emit(text_out)

    def handle_stderr(self) -> None:
        data_err = self.run.readAllStandardError()
        text_err = data_err.data().decode("utf-8", errors="replace")
        if text_err:
            self.stderr_ready.emit(text_err)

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

    def load_config_bsd(self, config_path: str) -> None:
        QProcess.startDetached("xdg-open", [config_path])
