# Copyright (c) cyberyurei2000 2026
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6.QtCore import QObject
import platform, shutil, os, subprocess


class Loader(QObject):
    def __init__(self):
        super(Loader, self).__init__()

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
