# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6.QtCore import QProcess, QProcessEnvironment, QObject, Signal
import platform, shutil, os, getpass, subprocess

class Loader(QObject):
    stdout_ready = Signal(str)
    stderr_ready = Signal(str)
    process_finished = Signal()

    def __init__(self):
        super().__init__()

    def load(self, option:str, prefix:str, locale:int, is_wow64:bool) -> None:
        self.run = QProcess()

        self.env = QProcessEnvironment.systemEnvironment()
        self.env.insert("WINEPREFIX", f"/home/{getpass.getuser()}/.local/share/wine/{prefix}")
        if is_wow64:
            self.env.insert("WINEARCH", "wow64")
        if locale == 1:
            self.env.insert("LC_ALL", "ja_JP.UTF-8")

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

    def is_kde(self) -> bool:
        if os.environ.get("XDG_CURRENT_DESKTOP") == "KDE":
            return True
        else:
            return False

    def is_wine(self) -> bool:
        if not shutil.which("wine"):
            return False
        else:
            return True

    def get_system(self) -> str:
        self.status = f"<strong>System:</strong> {platform.system()} — <strong>Wine:</strong> "

        if not self.is_wine():
            self.status += " Not installed"
        else:
            try:
                cmd = subprocess.run([str(shutil.which("wine")), "--version"], capture_output=True, text=True, timeout=5)
                if cmd.returncode == 0:
                    self.status += f"{cmd.stdout.strip()}"
                else:
                    self.status += "Unknown"
            except:
                self.status += "Unknown"

        return self.status
