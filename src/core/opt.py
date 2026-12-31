# Copyright (c) cyberyurei2000 2026-2027
# Released under the BSD 3-Clause License
# https://opensource.org/license/bsd-3-clause

import yaml
from pathlib import Path, PureWindowsPath
import os


class Opt():
    def __init__(self):
        super(Opt, self).__init__()

        self.file_opt = Path("config.yaml")

    def generate_opt(self) -> None:
        placeholder = {
            "prefix_path": "~/.local/share/wine/",
            "prefixes": [
                {
                    "name": "",
                    "desc": "",
                }
            ],
            "disable_case_sen": False,
            "shortcuts": [
                {
                    "path": "explorer.exe"
                },
                {
                    "path": "wineconsole"
                },
                {
                    "path": "winecfg"
                }
            ]
        }

        if not self.file_opt.exists():
            with open(self.file_opt, "w", encoding="utf-8") as f:
                yaml.safe_dump(placeholder, f, sort_keys=False)

    def get_config(self) -> str:
        return str(self.file_opt)

    def is_empty(self) -> bool:
        with open(self.file_opt, "r") as f:
            data = yaml.load(f, Loader=yaml.FullLoader)
            return data["prefixes"][0]["name"] == ""

    def get_path(self, prefix: str | None = None) -> str:
        with open(self.file_opt, "r") as f:
            data = yaml.load(f, Loader=yaml.FullLoader)
            path = os.path.expanduser(data["prefix_path"])

            if prefix == None:
                return data["prefix_path"]
            else:
                if self.not_case_sensitivity():
                    return f"{path}{prefix.lower()}"
                else:
                    return f"{path}{prefix}"

    def not_case_sensitivity(self) -> bool:
        with open(self.file_opt, "r") as f:
            data = yaml.load(f, Loader=yaml.FullLoader)
            return data["disable_case_sen"]

    def get_prefix_name(self, n: int) -> str:
        if self.is_empty():
            return "Empty"
        else:
            with open(self.file_opt, "r") as f:
                data = yaml.load(f, Loader=yaml.FullLoader)
                return data["prefixes"][n]["name"]

    def get_prefix_desc(self, n: int) -> str:
        if self.is_empty():
            return "Add your prefixes in the configuration file"
        else:
            with open(self.file_opt, "r") as f:
                data = yaml.load(f, Loader=yaml.FullLoader)
                desc = data["prefixes"][n]["desc"]

                if desc == "":
                    return "Description not provided"
                else:
                    return desc

    def get_prefix_len(self) -> int:
        with open(self.file_opt, "r") as f:
            data = yaml.load(f, Loader=yaml.FullLoader)
            return len(data["prefixes"])

    def get_shortcuts(self) -> list[str]:
        with open(self.file_opt, "r") as f:
            data = yaml.load(f, Loader=yaml.FullLoader)
            shortcuts = [item["path"] for item in data.get("shortcuts", [])]
            shortcuts.insert(0, "")
            return shortcuts

    def format_path(self, path: str) -> str:
        return PureWindowsPath(path).name
