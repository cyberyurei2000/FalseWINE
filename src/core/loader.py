# Copyright (c) cyberyurei2000 2026-2027
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

from PySide6 import QtCore
import distro
import platform, shutil, os, subprocess, sys


class Loader():
    def __init__(self):
        super(Loader, self).__init__()

    def is_kde(self) -> bool:
        return os.environ.get("XDG_CURRENT_DESKTOP") == "KDE"

    def is_linux(self) -> bool:
        return platform.system() == "Linux"

    def is_wine(self) -> bool:
        if self.is_linux():
            return shutil.which("wine") is not None
        else:
            return shutil.which("wine64.bin") is not None

    def get_sys(self) -> str:
        if self.is_linux():
            return f"{platform.system()} ({distro.id().title()})"
        else:
            return platform.system()

    def get_winever(self) -> str:
        self.winever = ""
        if self.is_linux():
            self.wine_cmd = str(shutil.which("wine"))
        else:
            self.wine_cmd = str(shutil.which("wine64.bin"))

        if not self.is_wine():
            self.winever += " Not installed"
        else:
            try:
                cmd = subprocess.run(
                    [self.wine_cmd, "--version"],
                    capture_output=True, text=True, timeout=5
                )
                if cmd.returncode == 0:
                    self.winever = cmd.stdout.strip().removeprefix("wine-").split()[0]
                else:
                    self.winever = "Unknown"
            except:
                self.winever = "Unknown"

        return self.winever

    def get_pyver(self) -> str:
        self.pyver = f"{sys.version_info.major}.{sys.version_info.minor}"
        return self.pyver

    def get_qtver(self) -> str:
        return ".".join(QtCore.qVersion().split(".")[:2])

    def get_cjk_locale(self) -> list[str]:
        try:
            self.cmd = subprocess.run(
                ["locale", "-a"],
                capture_output=True,
                text=True,
                check=True
            )
            locales_full = self.cmd.stdout.lower().splitlines()
            self.locales = [
                loc for loc in locales_full
                if "utf8" in loc.lower().replace("-", "").replace("_", "")
                or loc.lower().endswith((".utf-8", ".utf8"))
            ]
            self.locales = [loc.lower() for loc in self.locales]
        except:
            return []

        self.langs = [
            ("Japanese", ["ja_jp"]),
            ("Chinese",  ["zh_cn", "zh_tw", "zh_hk"]),
            ("Korean",   ["ko_kr"]),
        ]
        self.inst_locales = ["System default"]

        for lang, patterns in self.langs:
            matches = [loc for loc in self.locales if any(p in loc for p in patterns)]
            for m in matches:
                code = m.split(".")[0].split("@")[0]
                self.inst_locales.append(f"{lang} ({code})")

        return self.inst_locales
